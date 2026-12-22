import socket


def scan_port(host: str, port: int, timeout: float = 1.0) -> str:
    """Verifica se uma porta TCP específica aceita conexões.

    Retorna o estado observado da porta:
    - "open": conexão TCP aceita (handshake concluído).
    - "closed": conexão recusada pelo host (resposta RST).
    - "filtered": tempo limite esgotado sem resposta.
    - "error": outro erro de rede ou endereço inválido.
    """
    if not 1 <= port <= 65535:
        raise ValueError(f"Porta inválida: {port}. Use um valor entre 1 e 65535.")

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        try:
            sock.connect((host, port))
        except ConnectionRefusedError:
            return "closed"
        except TimeoutError:
            return "filtered"
        except OSError:
            return "error"
        else:
            return "open"
