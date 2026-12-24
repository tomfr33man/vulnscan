# Arquitetura do VulnScan

Este documento registra a arquitetura atual e a evolução planejada do **VulnScan**, um projeto educacional de scanner de portas TCP em Python.

> **Nota:** o núcleo de varredura (`scan_port` e `scan_ports`) e a suíte de testes de `scan_port()` (unitários e integração local em `127.0.0.1`) já existem. Os módulos marcados como *planejados* só serão criados quando suas respectivas etapas começarem.

## Princípios adotados

- **Separação de responsabilidades:** cada módulo deve resolver um único problema (entrada de dados, varredura, leitura de banner, checagens de segurança e geração de relatório).
- **Layout `src/`:** mantém o código-fonte isolado da documentação, testes e arquivos de configuração da raiz.
- **Biblioteca padrão primeiro no núcleo:** o scanner utiliza apenas módulos nativos do Python (`socket`, `collections.abc`, e futuramente `ipaddress`, `argparse`, `json`, `pathlib`). Dependências externas de desenvolvimento ficam isoladas em `requirements-dev.txt` (`pytest` e `pytest-cov`).
- **Evolução gradual:** criar novos arquivos somente quando forem realmente necessários, mantendo o repositório limpo.
- **Segurança por padrão:** desenvolver e testar apenas contra `127.0.0.1` (`localhost`) ou laboratórios próprios/autorizados.

## Estrutura de diretórios

### Estrutura existente hoje

| Caminho | Tipo | Estado | Responsabilidade |
| :--- | :--- | :--- | :--- |
| `.gitignore` | Arquivo | Existente | Ignora cache Python, `.venv/`, `.env`, `.vscode/`, relatórios gerados em `reports/*` (mantendo `.gitkeep`) e artefatos de teste/cobertura (`.pytest_cache/`, `.coverage`, `htmlcov/`). |
| `pyproject.toml` | Arquivo | Existente | Configura o `pytest` (`pythonpath = ["src"]`, `testpaths = ["tests"]`). |
| `README.md` | Arquivo | Existente | Visão geral do projeto (em inglês), status real, instruções de teste e aviso de uso ético. |
| `requirements.txt` | Arquivo | Existente (vazio) | Reservado para dependências externas de execução futuras, se necessárias. |
| `requirements-dev.txt` | Arquivo | Existente | Dependências de desenvolvimento/testes (`pytest` e `pytest-cov`). |
| `docs/architecture.md` | Arquivo | Existente | Documentação de arquitetura, responsabilidades e fluxo previsto. |
| `reports/.gitkeep` | Arquivo | Existente (vazio) | Mantém a pasta `reports/` rastreada pelo Git enquanto não há relatórios salvos. |
| `src/vulnscan/__init__.py` | Arquivo | Existente (vazio) | Marca `vulnscan` como pacote Python e poderá armazenar metadados (como versão). |
| `src/vulnscan/main.py` | Arquivo | Existente (vazio) | Ponto de entrada e orquestração geral entre os módulos. |
| `src/vulnscan/scanner.py` | Arquivo | Existente | Lógica central do scanner TCP: `scan_port()` (porta única) e `scan_ports()` (múltiplas portas únicas e ordenadas). |
| `tests/unit/test_scanner.py` | Arquivo | Existente | Testes unitários rápidos de `scan_port()` com `pytest` (fixture `mock_socket`, `side_effect`, `@pytest.mark.parametrize`: `open`, `closed`, `filtered`, `error` e portas inválidas). |
| `tests/integration/test_scanner_integration.py` | Arquivo | Existente | Testes de integração local de `scan_port()` usando sockets reais em `127.0.0.1` (porta aberta e fechada). |

*(Diretórios locais não versionados: `.git/`, `.venv/`, `.pytest_cache/` e artefatos de cobertura.)*

### Módulos planejados (ainda não criados)

| Caminho | Etapa prevista | Responsabilidade planejada |
| :--- | :--- | :--- |
| `src/vulnscan/cli.py` | Próxima etapa (CLI) | Ler e validar argumentos de linha de comando (host/IP, portas, timeout) antes da execução da varredura. |
| `src/vulnscan/reporter.py` | Relatórios | Formatar resultados para exibição no terminal e exportar relatórios em `reports/` (TXT/JSON). |
| `src/vulnscan/banner.py` | Identificação de serviços | Coleta básica de *banner* para tentar identificar o serviço rodando em portas abertas. |
| `src/vulnscan/data/common_services.json` | Identificação de serviços | Base local simples associando portas comuns a nomes esperados de serviço e notas didáticas. |
| `src/vulnscan/checks.py` | Verificações de segurança | Regras educativas simples para sinalizar possíveis riscos ou más configurações com base em porta e serviço identificados. |
| `tests/unit/test_cli.py` | Após CLI | Testes automatizados de validação de entradas e parsing de argumentos com `pytest`. |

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

Na versão mínima de CLI (próximos passos), o fluxo usará apenas `cli.py`, `main.py` e `scanner.py`, exibindo os resultados diretamente no terminal.

## Sequência de desenvolvimento

1. **Etapa 1 — Organização inicial:** concluída (`__init__.py`, `reports/.gitkeep`, `README.md`, `docs/architecture.md`).
2. **Etapa 2 — Protótipo mínimo:** concluída (`scan_port()` em `scanner.py`).
3. **Etapa 3 — Múltiplas portas:** concluída (`scan_ports()` em `scanner.py`).
4. **Etapa 4 — Testes automatizados (em andamento):** ambiente `pytest`/`pytest-cov` configurado e suíte de `scan_port()` concluída em `tests/unit/` e `tests/integration/` (11 testes passando, 81% de cobertura em `scanner.py`); próximo passo é testar `scan_ports()`.
5. **Etapa 5 — Interface CLI:** criar `cli.py` e integrar ao `main.py` com validação de argumentos.
6. **Etapa 6 — Relatórios:** formatar saída e salvar resultados em `reports/`.
7. **Etapa 7 — Concorrência controlada:** avaliar uso de `ThreadPoolExecutor` com limite de workers.
8. **Etapa 8 — Identificação de serviços:** criar `banner.py` e `data/common_services.json`.
9. **Etapa 9 — Verificações básicas de segurança:** criar `checks.py` com regras educativas e atenção a falsos positivos.

## Diretrizes de teste e segurança

- Executar testes e varreduras **exclusivamente** em `127.0.0.1` (`localhost`) ou em laboratórios próprios (máquinas virtuais/containers) com autorização explícita.
- Nunca versionar relatórios gerados com informações de ambiente em repositórios públicos (regra já aplicada no `.gitignore`).
