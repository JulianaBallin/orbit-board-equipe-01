<p align="center">
  <img src="../docs/assets/orbitboard-logo.png" alt="OrbitBoard" width="420" />
</p>

<p align="center">
  Suítes de testes funcionais automatizados do OrbitBoard: interface (UI) com Playwright e API com pytest e requests.
  <br />
  <em>Entrega Única | ESTCMP069 - Verificação, Validação e Teste | Equipe Tukano | UEA 2026/02</em>
</p>

---

<h2 align="center">Autoria</h2>

O OrbitBoard foi desenvolvido pela Equipe 01 do projeto original (ver [contribuições](../docs/contribuicoes.md)). As suítes de teste, a rastreabilidade e o relatório são de autoria da **Equipe Tukano**.

| Integrante da Equipe Tukano | GitHub |
| --- | --- |
| Ana Beatriz Maciel Nunes | [@anabeatrizmaciel](https://github.com/anabeatrizmaciel) |
| Fernando Luiz da Silva Freire | [@Fernando-Luizz](https://github.com/Fernando-Luizz) |
| Juliana Ballin Lima | [@JulianaBallin](https://github.com/JulianaBallin) |
| Marcelo Heitor de Almeida Lira | [@Marcelo-Heitor-de-Almeida-Lira](https://github.com/Marcelo-Heitor-de-Almeida-Lira) |

---

<h2 align="center">Tecnologias</h2>

<div align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img alt="Pytest" src="https://img.shields.io/badge/pytest-8-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white" />
  <img alt="Playwright" src="https://img.shields.io/badge/Playwright-Chromium-2EAD33?style=for-the-badge&logo=playwright&logoColor=white" />
  <img alt="Requests" src="https://img.shields.io/badge/Requests-API-F57C00?style=for-the-badge" />
  <img alt="Docker" src="https://img.shields.io/badge/Docker-Compose-2496ED?style=for-the-badge&logo=docker&logoColor=white" />
  <img alt="GitHub Actions" src="https://img.shields.io/badge/GitHub_Actions-CI-2088FF?style=for-the-badge&logo=githubactions&logoColor=white" />
</div>

---

<h2 align="center">Objetivo e escopo</h2>

Automatizar a verificação funcional do OrbitBoard, derivada dos 30 casos manuais da Entrega 1. A entrega contém:

| Suíte | Ferramenta | Testes | O que cobre |
| --- | --- | --- | --- |
| API | pytest + requests | 44 | 19 operações HTTP, status, corpo, valores limite e cenários de erro |
| UI | pytest + Playwright (Chromium) | 15 | 4 fluxos: Projetos, Tarefas, Equipe e Dashboard |

Os 30 casos manuais (CT01 a CT30) têm ao menos um teste automatizado. Os testes sem caso manual de origem apontam para um requisito (`NEW-nn`). A tabela completa está em [RASTREABILIDADE.md](RASTREABILIDADE.md).

### Fluxos críticos de UI

| Fluxo | Por que é crítico | Testes |
| --- | --- | --- |
| Projetos | Base do portfólio. Aplica unicidade de nome e bloqueio de exclusão com tarefa pendente | 4 |
| Tarefas | Núcleo do produto. Criação, mudança de status, histórico, arraste, filtros e exclusão | 5 |
| Equipe | Responsáveis alimentam projetos e tarefas. Aplica unicidade de email e integridade referencial | 4 |
| Dashboard | Consolida os indicadores e a preferência de tema | 2 |

---

<h2 align="center">Pré-requisitos</h2>

| Item | Versão | Uso |
| --- | --- | --- |
| Python | 3.12 ou superior (com `venv`) | Execução das suítes |
| Docker Engine e Compose | 24 e 2.20 ou superiores | Subir a aplicação alvo |
| make e curl | qualquer | Atalhos e verificação de saúde |
| Chromium do Playwright | instalado pelo `make setup` | Execução da UI |

---

<h2 align="center">Instalação e execução</h2>

Todos os comandos partem da pasta `testes-automatizados/`.

```bash
cd testes-automatizados
make setup      # cria .venv-orbitboard-testes, instala dependências e o Chromium
make up         # sobe frontend e backend (Docker, com limites de CPU, memória e logs)
make test-api   # suíte de API
make test-ui    # suíte de UI
make test-all   # as duas suítes e a matriz de rastreabilidade
make down       # encerra a aplicação e remove os volumes
```

`make menu` abre o menu interativo com as mesmas opções.

### Comandos diretos (sem make)

```bash
python3 -m venv .venv-orbitboard-testes
.venv-orbitboard-testes/bin/pip install -r requirements.txt
.venv-orbitboard-testes/bin/playwright install chromium
.venv-orbitboard-testes/bin/pytest api   # suíte de API
.venv-orbitboard-testes/bin/pytest ui    # suíte de UI
```

### Aplicação alvo em outros endereços

| Variável | Padrão |
| --- | --- |
| `ORBITBOARD_API_URL` | `http://localhost:5200` |
| `ORBITBOARD_UI_URL` | `http://localhost:5173` |

### Execução com a aplicação já no ar (modo depuração)

```bash
.venv-orbitboard-testes/bin/pytest ui --headed --slowmo 300
```

---

<h2 align="center">Decisões de qualidade</h2>

| Prática | Como foi aplicada |
| --- | --- |
| Independência | Cada teste cria os próprios dados por API com nomes únicos e remove tudo ao final (`workspace`) |
| Sem esperas fixas | Somente asserções com espera automática do Playwright (`expect`) e `expect_response` |
| Seletores estáveis | Papéis ARIA, rótulos de formulário e textos visíveis. Nenhum seletor por posição |
| Cenários negativos | 18 testes marcados com `negative`: duplicidade, limites, vínculos, inexistência e entrada inválida |
| Valor limite | Parametrização dos limites de nome (2 a 81) e de estimativa (0 a 201) |
| Paralelismo | A suíte passa com `pytest -n 2` (pytest-xdist) |
| Segurança do ambiente | Override de Compose com `restart: "no"`, limite de memória, CPU, processos e rotação de logs |

---

<h2 align="center">Estrutura</h2>

```text
testes-automatizados/
|-- api/                       # testes de API (projetos, tarefas, equipe, dashboard e saúde)
|-- ui/                        # testes de UI (projetos, tarefas, equipe e dashboard)
|-- support/                   # cliente HTTP e fábrica de dados com limpeza
|-- scripts/                   # gerador da matriz de rastreabilidade
|-- relatorio/                 # relatório em LaTeX e PDF com capturas de tela
|-- evidencias/                # relatórios HTML, JUnit XML, JSON e capturas
|-- docker-compose.testes.yml  # limites de recursos e logs para o ambiente de teste
|-- conftest.py                # fixtures, captura de tela e resultados
|-- Makefile                   # make menu
|-- RASTREABILIDADE.md         # tabela teste -> caso manual ou requisito
`-- requirements.txt
```

---

<h2 align="center">Evidências de execução</h2>

| Evidência | Arquivo |
| --- | --- |
| Relatório HTML da API | [evidencias/relatorio-api.html](evidencias/relatorio-api.html) |
| Relatório HTML da UI | [evidencias/relatorio-ui.html](evidencias/relatorio-ui.html) |
| JUnit XML | [evidencias/junit-api.xml](evidencias/junit-api.xml), [evidencias/junit-ui.xml](evidencias/junit-ui.xml) |
| Capturas de tela dos passos | [evidencias/capturas/](evidencias/capturas/) |
| Capturas finais de cada teste | [evidencias/capturas/finais/](evidencias/capturas/finais/) |
| Relatório com capturas (PDF) | [relatorio/relatorio-testes-automatizados.pdf](relatorio/relatorio-testes-automatizados.pdf) |
| Rastreabilidade | [RASTREABILIDADE.md](RASTREABILIDADE.md) |

Em cada push e pull request, o job `functional-tests` do [workflow de CI](../.github/workflows/ci.yml) executa as duas suítes e publica a pasta `evidencias/` como artefato.

---

<h2 align="center">Extras</h2>

| Item extra | Onde está | Evidência |
| --- | --- | --- |
| Testes de unidade | `frontend/src/**/*.test.js(x)` (vitest) e `backend/OrbitBoard.Api.Tests` (xUnit) | 17 arquivos e 131 testes de frontend aprovados. Saída em [evidencias/unitarios-frontend-cobertura.txt](evidencias/unitarios-frontend-cobertura.txt) |
| Cobertura de código | `npm run test:coverage` em `frontend/` | 95,27% de instruções e 95,33% de linhas, acima de 70% em todos os módulos testados |
| Mocks ou stubs | `vi.mock`, `vi.fn` e `vi.spyOn` nos testes de `frontend/src` | A API HTTP e o serviço de tema são isolados nos testes de páginas e componentes |
| Pipeline de CI/CD | [.github/workflows/ci.yml](../.github/workflows/ci.yml) | Badge no [README principal](../README.mdx). Jobs: backend, frontend, containers e functional-tests |

Itens não entregues: TDD, mutation testing e relatório de qualidade.
