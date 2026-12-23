
from unittest.mock import MagicMock

from vulnscan import scanner


def test_scan_port_returns_open_when_connection_succeeds(monkeypatch):
    # Arrange: prepara o socket simulado
    mock_sock = MagicMock()
    mock_sock.__enter__.return_value = mock_sock

    mock_socket = MagicMock(return_value=mock_sock)

    monkeypatch.setattr(scanner.socket, "socket", mock_socket)

    # Act: executa a função que queremos testar
    result = scanner.scan_port("127.0.0.1", 80, timeout=2.5)

    # Assert: verifica os resultados
    assert result == "open"

    mock_socket.assert_called_once_with(
        scanner.socket.AF_INET,
        scanner.socket.SOCK_STREAM
    )

    mock_sock.settimeout.assert_called_once_with(2.5)

    mock_sock.connect.assert_called_once_with(("127.0.0.1", 80))

    mock_sock.__exit__.assert_called_once()
