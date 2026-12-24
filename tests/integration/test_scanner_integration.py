import socket

from vulnscan import scanner


def test_scan_port_integration_open_local_port():
    """Valida conexão TCP real contra um servidor efêmero em 127.0.0.1."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.bind(("127.0.0.1", 0))
        server.listen(1)
        port = server.getsockname()[1]

        result = scanner.scan_port("127.0.0.1", port, timeout=1.0)

    assert result == "open"


def test_scan_port_integration_closed_local_port():
    """Valida recusa TCP real em porta efêmera recém-fechada em 127.0.0.1.

    Observação: existe uma pequena janela teórica de race condition (TOCTOU)
    entre fechar o servidor e chamar scan_port(), caso outro processo ocupe
    a mesma porta. O timeout=3.0 evita falso "filtered" quando a recusa local
    leva ~2s neste ambiente Windows, mas não é uma garantia universal.
    """
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.bind(("127.0.0.1", 0))
        port = server.getsockname()[1]

    result = scanner.scan_port("127.0.0.1", port, timeout=3.0)

    assert result == "closed"
