# Arquitetura do VulnScan

Este documento registra a arquitetura inicial e a evolução planejada do **VulnScan**, um projeto educacional de scanner de portas TCP em Python.

> **Nota:** o projeto está na **Etapa 1 (Arquitetura e organização)**. Nenhuma funcionalidade de varredura foi implementada ainda; os módulos marcados como *planejados* só serão criados quando suas respectivas etapas começarem.

## Princípios adotados

- **Separação de responsabilidades:** cada módulo deve resolver um único problema (entrada de dados, varredura, leitura de banner, checagens de segurança e geração de relatório).
- **Layout `src/`:** mantém o código-fonte isolado da documentação, testes e arquivos de configuração da raiz.
- **Biblioteca padrão primeiro:** evitar dependências externas no início, utilizando módulos nativos do Python (`socket`, `ipaddress`, `argparse`, `json`, `pathlib`, `unittest`).
- **Evolução gradual:** criar novos arquivos somente quando forem realmente necessários, mantendo o repositório limpo.
- **Segurança por padrão:** desenvolver e testar apenas contra `127.0.0.1` (`localhost`) ou laboratórios próprios/autorizados.

## Estrutura de diretórios

### Estrutura existente hoje

| Caminho | Tipo | Estado | Responsabilidade |
| :--- | :--- | :--- | :--- |
| `.gitignore` | Arquivo | Existente | Ignora cache Python, `.venv/`, `.env`, `.vscode/` e arquivos gerados em `reports/*` (mantendo `.gitkeep`). |
| `README.md` | Arquivo | Existente | Visão geral do projeto, status real, tecnologias e aviso de uso ético. |
| `requirements.txt` | Arquivo | Existente (vazio) | Reservado para dependências externas futuras, se necessárias. |
| `docs/architecture.md` | Arquivo | Existente | Documentação de arquitetura, responsabilidades e fluxo previsto. |
| `reports/.gitkeep` | Arquivo | Existente (vazio) | Mantém a pasta `reports/` rastreada pelo Git enquanto não há relatórios salvos. |
| `src/vulnscan/__init__.py` | Arquivo | Existente (vazio) | Marca `vulnscan` como pacote Python e poderá armazenar metadados (como versão). |
| `src/vulnscan/main.py` | Arquivo | Existente (vazio) | Ponto de entrada e orquestração geral entre os módulos. |
| `tests/` | Diretório | Existente (vazio) | Reservado para testes automatizados futuros. |

*(Diretórios locais não versionados: `.git/` para controle de versão e `.venv/` para o ambiente virtual Python 3.15.3.)*

### Módulos planejados (ainda não criados)

| Caminho | Etapa prevista | Responsabilidade planejada |
| :--- | :--- | :--- |
| `src/vulnscan/scanner.py` | Etapas 2–3 | Lógica central do scanner TCP: abrir/fechar sockets com timeout, testar uma ou várias portas e retornar o estado (aberta, fechada ou timeout). |
| `src/vulnscan/cli.py` | Etapa 4 | Ler e validar argumentos de linha de comando (host/IP, portas, timeout) antes da execução da varredura. |
| `src/vulnscan/reporter.py` | Etapa 5 | Formatar resultados para exibição no terminal e exportar relatórios em `reports/` (TXT/JSON). |
| `src/vulnscan/banner.py` | Etapa 7 | Coleta básica de *banner* para tentar identificar o serviço rodando em portas abertas. |
| `src/vulnscan/data/common_services.json` | Etapa 7 | Base local simples associando portas comuns a nomes esperados de serviço e notas didáticas. |
| `src/vulnscan/checks.py` | Etapa 8 | Regras educativas simples para sinalizar possíveis riscos ou más configurações com base em porta e serviço identificados. |
| `tests/__init__.py`, `tests/test_cli.py`, `tests/test_scanner.py` | Etapa 9 | Testes automatizados de validação de entradas e da lógica do scanner usando apenas ambiente local simulado. |

## Fluxo de execução previsto

Quando o projeto estiver implementado até a etapa de análise básica, o fluxo planejado entre os módulos será:

```mermaid
flowchart LR
    User["Usuario (terminal)"] --> CLI["cli.py (entrada e validacao)"]
    CLI --> Main["main.py (orquestracao)"]
    Main --> Scanner["scanner.py (varredura TCP)"]
    Scanner --> Banner["banner.py (identificacao de servico)"]
    Data["data/common_services.json"] --> Banner
    Banner --> Checks["checks.py (checagens basicas)"]
    Checks --> Reporter["reporter.py (saida e relatorio)"]
    Reporter --> Terminal["Terminal"]
    Reporter --> Reports["reports/ (JSON/TXT)"]
```

Na versão mínima inicial (Etapas 2 a 4), o fluxo usará apenas `cli.py`, `main.py` e `scanner.py`, exibindo os resultados diretamente no terminal.

## Sequência de desenvolvimento

1. **Etapa 1 — Organização inicial:** corrigir `__init__.py`, adicionar `reports/.gitkeep`, alinhar `README.md` e documentar arquitetura.
2. **Etapa 2 — Protótipo mínimo:** verificar uma porta em um host local (`127.0.0.1`).
3. **Etapa 3 — Múltiplas portas:** estender a varredura para lista ou intervalo de portas com tratamento de erros.
4. **Etapa 4 — Interface CLI:** criar `cli.py` e integrar ao `main.py` com validação de argumentos.
5. **Etapa 5 — Relatórios:** formatar saída e salvar resultados em `reports/`.
6. **Etapa 6 — Concorrência controlada:** avaliar uso de `ThreadPoolExecutor` com limite de workers.
7. **Etapa 7 — Identificação de serviços:** criar `banner.py` e `data/common_services.json`.
8. **Etapa 8 — Verificações básicas de segurança:** criar `checks.py` com regras educativas e atenção a falsos positivos.
9. **Etapa 9 — Testes automatizados:** estruturar `tests/` com `unittest` rodando isoladamente em ambiente local.

## Diretrizes de teste e segurança

- Executar testes e varreduras **exclusivamente** em `127.0.0.1` (`localhost`) ou em laboratórios próprios (máquinas virtuais/containers) com autorização explícita.
- Nunca versionar relatórios gerados com informações de ambiente em repositórios públicos (regra já aplicada no `.gitignore`).
