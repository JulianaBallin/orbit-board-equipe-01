# Alvos de teste incluidos pelo Makefile da raiz.
# Uso: make tests-help | make tests-functional | make tests-all
TESTS_DIR      := tests
TESTS_VENV     := $(TESTS_DIR)/.venv-orbitboard-testes
TESTS_PY       := $(TESTS_VENV)/bin/python
TESTS_PYTEST   := $(TESTS_VENV)/bin/pytest
TESTS_COMPOSE  := $(COMPOSE) -f docker-compose.yml -f $(TESTS_DIR)/docker-compose.tests.yml
TESTS_EVIDENCE := $(TESTS_DIR)/evidencias

.PHONY: tests-help tests-venv tests-setup tests-up tests-down tests-health tests-api tests-ui \
	tests-functional tests-unit tests-unit-python tests-mutation tests-all tests-report tests-clean

tests-help:
	@printf "$(BLUE)Alvos de teste$(RESET)\n"
	@printf "  make tests-setup       Cria a venv, instala dependencias e o Chromium do Playwright\n"
	@printf "  make tests-up          Sobe a aplicacao com limites de CPU, memoria e logs\n"
	@printf "  make tests-api         Suite funcional de API (pytest + requests)\n"
	@printf "  make tests-ui          Suite funcional de UI (pytest + Playwright)\n"
	@printf "  make tests-functional  API e UI, com evidencias e matriz de rastreabilidade\n"
	@printf "  make tests-unit        Unidade: ferramentas Python, backend (xUnit) e frontend (vitest)\n"
	@printf "  make tests-unit-python Unidade das ferramentas de teste, com cobertura (coverage.py)\n"
	@printf "  make tests-mutation    Mutation testing das ferramentas de teste (mutmut)\n"
	@printf "  make tests-all         Unidade e funcionais\n"
	@printf "  make tests-report      Relatorio em PDF com as capturas de tela\n"
	@printf "  make tests-down        Encerra a aplicacao de teste e remove volumes\n"
	@printf "  make tests-clean       Remove as evidencias geradas\n"

tests-venv:
	@test -d $(TESTS_VENV) || python3 -m venv $(TESTS_VENV)

tests-setup: tests-venv
	@printf "$(BLUE)Instalando dependencias dos testes...$(RESET)\n"
	@$(TESTS_PY) -m pip install --quiet --upgrade pip
	@$(TESTS_PY) -m pip install --quiet -r $(TESTS_DIR)/requirements.txt
	@$(TESTS_VENV)/bin/playwright install chromium
	@printf "$(GREEN)Ambiente de testes preparado.$(RESET)\n"

tests-up: setup-env
	@printf "$(BLUE)Subindo a aplicacao de teste...$(RESET)\n"
	@$(TESTS_COMPOSE) up --build --detach --wait
	@$(MAKE) --no-print-directory health

tests-down:
	@$(TESTS_COMPOSE) down --volumes --remove-orphans

tests-api:
	@mkdir -p $(TESTS_EVIDENCE)/api
	@cd $(TESTS_DIR) && .venv-orbitboard-testes/bin/pytest functional/api -p no:cacheprovider -v \
		--junitxml=evidencias/api/junit.xml --html=evidencias/api/relatorio.html --self-contained-html

tests-ui:
	@mkdir -p $(TESTS_EVIDENCE)/ui
	@cd $(TESTS_DIR) && .venv-orbitboard-testes/bin/pytest functional/ui -p no:cacheprovider -v \
		--junitxml=evidencias/ui/junit.xml --html=evidencias/ui/relatorio.html --self-contained-html

tests-functional:
	@$(MAKE) --no-print-directory tests-api
	@$(MAKE) --no-print-directory tests-ui
	@$(TESTS_PY) $(TESTS_DIR)/scripts/gerar_rastreabilidade.py

tests-unit-python:
	@mkdir -p $(TESTS_EVIDENCE)/unitarios/python
	@cd $(TESTS_DIR) && .venv-orbitboard-testes/bin/pytest unit -p no:cacheprovider -q --cov --cov-report=term-missing \
		--cov-report=xml:evidencias/unitarios/python/coverage.xml --cov-report=html:evidencias/unitarios/python/html \
		--junitxml=evidencias/unitarios/python/junit.xml | tee evidencias/unitarios/python/cobertura.txt
	@rm -f $(TESTS_DIR)/.coverage

tests-mutation:
	@mkdir -p $(TESTS_EVIDENCE)/mutation
	@cd $(TESTS_DIR) && rm -rf mutants && .venv-orbitboard-testes/bin/mutmut run
	@cd $(TESTS_DIR) && .venv-orbitboard-testes/bin/mutmut export-cicd-stats >/dev/null \
		&& cp mutants/mutmut-cicd-stats.json evidencias/mutation/mutmut-estatisticas.json
	@cd $(TESTS_DIR) && .venv-orbitboard-testes/bin/mutmut results --all true 2>/dev/null > evidencias/mutation/mutmut-resultados.txt
	@cat $(TESTS_EVIDENCE)/mutation/mutmut-estatisticas.json

tests-unit: tests-unit-python test

tests-all: tests-unit tests-functional

tests-report:
	@command -v pdflatex >/dev/null || { printf "pdflatex nao encontrado.\n"; exit 1; }
	@$(TESTS_PY) $(TESTS_DIR)/scripts/gerar_tabelas_relatorio.py
	@cd $(TESTS_DIR)/relatorio && pdflatex -interaction=nonstopmode -halt-on-error relatorio-testes-automatizados.tex >/dev/null \
		&& pdflatex -interaction=nonstopmode -halt-on-error relatorio-testes-automatizados.tex >/dev/null
	@cd $(TESTS_DIR)/relatorio && rm -f *.aux *.log *.out *.toc
	@printf "$(GREEN)Relatorio em $(TESTS_DIR)/relatorio/relatorio-testes-automatizados.pdf$(RESET)\n"

tests-clean:
	@rm -rf $(TESTS_EVIDENCE)/ui/capturas $(TESTS_EVIDENCE)/*/*.html $(TESTS_EVIDENCE)/*/*.xml $(TESTS_EVIDENCE)/*/resultados.json
