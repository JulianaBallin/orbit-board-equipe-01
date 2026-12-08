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

Os alvos de teste fazem parte do `Makefile` da raiz do repositório (definidos em [tests.mk](tests.mk)). Execute a partir da raiz:

```bash
make tests-setup       # cria tests/.venv-orbitboard-testes, instala dependências e o Chromium
make tests-up          # sobe frontend e backend (Docker, com limites de CPU, memória e logs)
make tests-api         # suíte de API
make tests-ui          # suíte de UI
make tests-functional  # as duas suítes e a matriz de rastreabilidade
make tests-unit        # unidade: ferramentas Python, backend e frontend
make tests-mutation    # mutation testing das ferramentas
make tests-report      # relatório em PDF
make tests-down        # encerra a aplicação e remove os volumes
```

`make menu` abre o menu interativo (opções 13 a 19) e `make tests-help` lista os alvos.

### Comandos diretos (sem make)

```bash
cd tests
python3 -m venv .venv-orbitboard-testes
.venv-orbitboard-testes/bin/pip install -r requirements.txt
.venv-orbitboard-testes/bin/playwright install chromium
.venv-orbitboard-testes/bin/pytest functional/api   # suíte de API
.venv-orbitboard-testes/bin/pytest functional/ui    # suíte de UI
.venv-orbitboard-testes/bin/pytest unit --cov       # unidade das ferramentas
```

### Aplicação alvo em outros endereços

| Variável | Padrão |
| --- | --- |
| `ORBITBOARD_API_URL` | `http://localhost:5200` |
| `ORBITBOARD_UI_URL` | `http://localhost:5173` |

### Execução com a aplicação já no ar (modo depuração)

```bash
cd tests && .venv-orbitboard-testes/bin/pytest functional/ui --headed --slowmo 300
```

---

<h2 align="center">Decisões de qualidade</h2>

| Prática | Como foi aplicada |
| --- | --- |
| Independência | Cada teste cria os próprios dados por API com nomes únicos e remove tudo ao final (`workspace`) |
| Sem esperas fixas | Somente asserções com espera automática do Playwright (`expect`) e `expect_response` |
| Seletores estáveis | Papéis ARIA, rótulos de formulário e textos visíveis. Nenhum seletor por posição |
| Cenários negativos | 22 testes marcados com `negative`: duplicidade, limites, vínculos, inexistência e entrada inválida |
| Valor limite | Parametrização dos limites de nome (2 a 81) e de estimativa (0 a 201) |
| Paralelismo | A suíte passa com `pytest -n 2` (pytest-xdist) |
| Segurança do ambiente | Override de Compose com `restart: "no"`, limite de memória, CPU, processos e rotação de logs |

---

<h2 align="center">Estrutura</h2>

```text
tests/
├── functional/{api,ui,support}   # suítes funcionais e fábrica de dados
├── unit/                         # testes de unidade das ferramentas (com mocks)
├── tooling/                      # catálogo, rastreabilidade e LaTeX (desenvolvidos com TDD)
├── scripts/                      # geradores de rastreabilidade e tabelas do relatório
├── evidencias/{api,ui,unitarios,mutation,tdd}
├── relatorio/                    # relatório em LaTeX e PDF
├── tests.mk                      # alvos do Makefile da raiz
├── docker-compose.tests.yml      # limites de recursos e logs do ambiente de teste
├── RASTREABILIDADE.md
└── RELATORIO-QUALIDADE.md
```

Status da entrega, evidências de cada item e a seção Extras estão no [README principal](../README.mdx).
