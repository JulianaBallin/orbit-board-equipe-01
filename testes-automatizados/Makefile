SHELL := /bin/bash
.DEFAULT_GOAL := menu

VENV := .venv-orbitboard-testes
PY := $(VENV)/bin/python
PYTEST := $(VENV)/bin/pytest
REPO_ROOT := ..
COMPOSE := docker compose -f $(REPO_ROOT)/docker-compose.yml -f docker-compose.testes.yml --project-directory $(REPO_ROOT)
EVID := evidencias

BLUE := \033[1;34m
CYAN := \033[1;36m
GREEN := \033[1;32m
YELLOW := \033[1;33m
RESET := \033[0m

.PHONY: menu help venv setup up down health test-api test-ui test-all report clean-evidence

menu:
	@printf "$(BLUE)============================================================$(RESET)\n"
	@printf "$(BLUE)   OrbitBoard | Testes funcionais automatizados$(RESET)\n"
	@printf "$(BLUE)============================================================$(RESET)\n"
	@printf "$(CYAN)  1$(RESET)  Preparar ambiente (venv, dependencias e navegador)\n"
	@printf "$(CYAN)  2$(RESET)  Subir a aplicacao com Docker (com limites de recursos e logs)\n"
	@printf "$(CYAN)  3$(RESET)  Executar a suite de API (pytest + requests)\n"
	@printf "$(CYAN)  4$(RESET)  Executar a suite de UI (pytest + Playwright)\n"
	@printf "$(CYAN)  5$(RESET)  Executar as duas suites e gerar evidencias\n"
	@printf "$(CYAN)  6$(RESET)  Verificar a saude da aplicacao\n"
	@printf "$(CYAN)  7$(RESET)  Encerrar a aplicacao e limpar volumes\n"
	@printf "$(CYAN)  0$(RESET)  Sair\n"
	@read -r -p "Escolha uma opcao: " OPTION; \
	case "$$OPTION" in \
		1) $(MAKE) setup ;; 2) $(MAKE) up ;; 3) $(MAKE) test-api ;; 4) $(MAKE) test-ui ;; \
		5) $(MAKE) test-all ;; 6) $(MAKE) health ;; 7) $(MAKE) down ;; 0) printf "Encerrado.\n" ;; \
		*) printf "$(YELLOW)Opcao invalida.$(RESET)\n"; exit 1 ;; \
	esac

help:
	@printf "make setup      Cria a venv, instala dependencias e o Chromium do Playwright\n"
	@printf "make up         Sobe a aplicacao (Docker Compose com limites de CPU, memoria e logs)\n"
	@printf "make test-api   Executa a suite de API e gera relatorio HTML e JUnit XML\n"
	@printf "make test-ui    Executa a suite de UI e gera relatorio HTML, JUnit XML e capturas\n"
	@printf "make test-all   Executa as duas suites e atualiza a matriz de rastreabilidade\n"
	@printf "make health     Consulta os health checks do backend e do frontend\n"
	@printf "make report    Gera o relatorio em PDF com as capturas de tela\n"
	@printf "make down       Encerra a aplicacao e remove os volumes criados\n"

venv:
	@test -d $(VENV) || python3 -m venv $(VENV)

setup: venv
	@printf "$(BLUE)Instalando dependencias...$(RESET)\n"
	@$(PY) -m pip install --quiet --upgrade pip
	@$(PY) -m pip install --quiet -r requirements.txt
	@$(VENV)/bin/playwright install chromium
	@printf "$(GREEN)Ambiente preparado.$(RESET)\n"

up:
	@test -f $(REPO_ROOT)/.env || cp $(REPO_ROOT)/.env.example $(REPO_ROOT)/.env
	@$(COMPOSE) up --build --detach --wait
	@$(MAKE) health

health:
	@curl --fail --silent --show-error http://localhost:5200/health && printf "\n"
	@curl --fail --silent --show-error http://localhost:5173/health && printf "\n"

test-api:
	@mkdir -p $(EVID)
	@$(PYTEST) api -p no:cacheprovider -v --junitxml=$(EVID)/junit-api.xml \
		--html=$(EVID)/relatorio-api.html --self-contained-html

test-ui:
	@mkdir -p $(EVID)
	@$(PYTEST) ui -p no:cacheprovider -v --junitxml=$(EVID)/junit-ui.xml \
		--html=$(EVID)/relatorio-ui.html --self-contained-html

test-all:
	@$(MAKE) --no-print-directory test-api
	@$(MAKE) --no-print-directory test-ui
	@$(PY) scripts/gerar_rastreabilidade.py

report:
	@$(PY) scripts/gerar_tabelas_relatorio.py
	@cd relatorio && pdflatex -interaction=nonstopmode -halt-on-error relatorio-testes-automatizados.tex >/dev/null && pdflatex -interaction=nonstopmode -halt-on-error relatorio-testes-automatizados.tex >/dev/null
	@cd relatorio && rm -f *.aux *.log *.out *.toc
	@printf "$(GREEN)Relatorio em relatorio/relatorio-testes-automatizados.pdf$(RESET)\n"

down:
	@$(COMPOSE) down --volumes --remove-orphans

clean-evidence:
	@rm -rf $(EVID)/capturas $(EVID)/*.html $(EVID)/*.xml $(EVID)/*.json
