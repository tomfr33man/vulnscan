import socket
from collections.abc import Iterable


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


def scan_ports(
    host: str,
    ports: Iterable[int],
    timeout: float = 1.0,
) -> dict[int, str]:
    """Verifica várias portas TCP em um mesmo host.

    Remove portas duplicadas e testa em ordem crescente, retornando
    um dicionário no formato {porta: status}.
    """
    results: dict[int, str] = {}
    for port in sorted(set(ports)):
        results[port] = scan_port(host, port, timeout=timeout)
    return results
