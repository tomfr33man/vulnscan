import socket
from unittest.mock import MagicMock

import pytest

from vulnscan import scanner


@pytest.fixture
def mock_socket(monkeypatch):
    """Substitui socket.socket por um mock reutilizável em testes unitários."""
    sock = MagicMock()
    sock.__enter__.return_value = sock
    socket_cls = MagicMock(return_value=sock)
    monkeypatch.setattr(scanner.socket, "socket", socket_cls)
    return socket_cls, sock


def test_scan_port_returns_open_when_connection_succeeds(mock_socket):
    # Arrange
    socket_cls, sock = mock_socket

    # Act
    result = scanner.scan_port("127.0.0.1", 80, timeout=2.5)

    # Assert
    assert result == "open"
    socket_cls.assert_called_once_with(
        scanner.socket.AF_INET,
        scanner.socket.SOCK_STREAM,
    )
    sock.settimeout.assert_called_once_with(2.5)
    sock.connect.assert_called_once_with(("127.0.0.1", 80))
    sock.__exit__.assert_called_once()


@pytest.mark.parametrize(
    ("error", "expected_status"),
    [
        (ConnectionRefusedError(), "closed"),
        (TimeoutError(), "filtered"),
        (socket.gaierror("DNS failure"), "error"),
        (OSError("Network unreachable"), "error"),
    ],
)
def test_scan_port_maps_socket_errors_to_status(
    mock_socket,
    error,
    expected_status,
):
    # Arrange
    _, sock = mock_socket
    sock.connect.side_effect = error

    # Act
    result = scanner.scan_port("127.0.0.1", 80, timeout=1.5)

    # Assert
    assert result == expected_status
    sock.settimeout.assert_called_once_with(1.5)
    sock.connect.assert_called_once_with(("127.0.0.1", 80))
    sock.__exit__.assert_called_once()


@pytest.mark.parametrize("invalid_port", [0, -1, 65536, 70000])
def test_scan_port_raises_value_error_for_invalid_port(
    mock_socket,
    invalid_port,
):
    # Arrange
    socket_cls, _ = mock_socket

    # Act / Assert
    with pytest.raises(ValueError, match="Porta inválida"):
        scanner.scan_port("127.0.0.1", invalid_port)

    socket_cls.assert_not_called()
