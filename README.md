# VulnScan

Projeto educacional de scanner de portas TCP desenvolvido em Python, com evolução planejada para identificação básica de serviços e verificações iniciais de segurança.

## Sobre o projeto

O **VulnScan** é meu primeiro projeto de cibersegurança, criado com foco em aprendizado prático de Python, fundamentos de redes TCP/IP e boas práticas de desenvolvimento de software.

O objetivo é construir a ferramenta de forma incremental, compreendendo cada etapa da arquitetura e da implementação, utilizando inicialmente apenas a biblioteca padrão do Python.

## Status atual

**Em fase inicial (Etapa 1 — Arquitetura e organização).**

Nenhuma funcionalidade de varredura foi implementada até o momento. Os arquivos Python atuais (`src/vulnscan/__init__.py` e `src/vulnscan/main.py`) estão vazios, servindo apenas como base estrutural.

## O que já existe

- Repositório Git inicializado e configurado com remoto no GitHub.
- Ambiente virtual Python (`.venv/`) configurado com Python 3.15.3.
- `.gitignore` configurado para Python, ambiente virtual, variáveis de ambiente e relatórios gerados em `reports/`.
- `requirements.txt` criado (vazio, pois não há dependências externas no momento).
- Estrutura inicial de diretórios no padrão `src/` (`src/vulnscan/`, `docs/`, `reports/` e `tests/`).
- `reports/.gitkeep` para manter a pasta de relatórios versionada mesmo vazia.
- Documentação inicial de arquitetura em `docs/architecture.md`.

## Funcionalidades planejadas (ainda não implementadas)

- Varredura de porta TCP única e de listas/intervalos de portas.
- Interface de linha de comando (CLI) com validação de entradas (IP/host, portas e timeout).
- Geração de relatórios organizados no terminal e em arquivo (ex.: JSON/TXT) dentro de `reports/`.
- Concorrência controlada para melhorar o tempo de varredura.
- Identificação básica de serviços por meio de *banner grabbing*.
- Verificações educativas de vulnerabilidades e más configurações comuns.
- Testes automatizados locais em `tests/`.

## Estrutura atual

```text
vulnscan/
├── .gitignore
├── README.md
├── requirements.txt
├── docs/
│   └── architecture.md
├── reports/
│   └── .gitkeep
├── src/
│   └── vulnscan/
│       ├── __init__.py
│       └── main.py
└── tests/
```

Consulte [docs/architecture.md](docs/architecture.md) para ver a proposta completa de evolução da arquitetura e a responsabilidade prevista de cada módulo.

## Tecnologias

- Python 3.15.3 (com foco inicial na biblioteca padrão)
- Git
- GitHub

## Aviso de uso ético e legal

Este projeto destina-se **exclusivamente para fins educacionais** e testes em ambientes próprios (como `localhost` / `127.0.0.1` e laboratórios controlados) ou em sistemas com **autorização prévia e documentada**. Não utilize esta ferramenta contra sistemas, APIs ou domínios de terceiros sem permissão explícita.
