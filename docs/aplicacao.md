<p align="center">
  <img src="assets/orbitboard-logo.png" alt="OrbitBoard" width="420" />
</p>

# Documentação da aplicação OrbitBoard

Este documento reúne a descrição detalhada do OrbitBoard: funcionalidades, arquitetura, execução, rotas, API, configuração, estrutura e limitações. O [README principal](../README.mdx) foca nos testes funcionais automatizados da Entrega Única.

| Tema | Seção |
| --- | --- |
| Visão geral | [Descrição do projeto](#descrição-do-projeto) |
| O que o sistema faz | [Funcionalidades](#funcionalidades) |
| Como é construído | [Tecnologias](#tecnologias-utilizadas) e [Arquitetura](#arquitetura) |
| Como executar | [Docker](#como-executar-com-docker), [local](#como-executar-localmente) e [menu de comandos](#menu-de-comandos) |
| Integração | [URLs](#urls-de-acesso), [rotas](#rotas-do-frontend), [API REST](#api-rest) e [variáveis](#variáveis-de-ambiente) |
| Projeto | [Estrutura](#estrutura-do-projeto), [evidências do desenvolvimento](#testes-e-evidências-do-desenvolvimento), [limitações](#limitações) e [contribuição](#fluxo-de-contribuição) |

Documentos complementares: [arquitetura](arquitetura.md), [contrato da API](contrato-api.md), [fluxo Git](fluxo-git.md) e [contribuições](contribuicoes.md).

---

## Tecnologias utilizadas

<div align="center">
  <img alt=".NET" src="https://img.shields.io/badge/.NET-8.0-512BD4?style=for-the-badge&logo=dotnet&logoColor=white" />
  <img alt="ASP.NET Core" src="https://img.shields.io/badge/ASP.NET_Core-API-512BD4?style=for-the-badge&logo=dotnet&logoColor=white" />
  <img alt="React" src="https://img.shields.io/badge/React-18-61DAFB?style=for-the-badge&logo=react&logoColor=black" />
  <img alt="React Router" src="https://img.shields.io/badge/React_Router-7-CA4245?style=for-the-badge&logo=reactrouter&logoColor=white" />
  <img alt="Vite" src="https://img.shields.io/badge/Vite-8-646CFF?style=for-the-badge&logo=vite&logoColor=white" />
  <img alt="Docker" src="https://img.shields.io/badge/Docker-Compose-2496ED?style=for-the-badge&logo=docker&logoColor=white" />
  <img alt="Nginx" src="https://img.shields.io/badge/Nginx-1.27-009639?style=for-the-badge&logo=nginx&logoColor=white" />
  <img alt="Swagger" src="https://img.shields.io/badge/Swagger-OpenAPI-85EA2D?style=for-the-badge&logo=swagger&logoColor=black" />
</div>

---

## Descrição do projeto

O **OrbitBoard** é uma aplicação acadêmica de gestão de projetos e tarefas. A solução permite acompanhar indicadores em um dashboard, cadastrar projetos, organizar tarefas por status e prioridade, filtrar o trabalho e consultar os integrantes disponíveis.

O objetivo didático é demonstrar a integração real entre um frontend React e uma API ASP.NET Core, incluindo comunicação HTTP e JSON, validação, tratamento de erros, CORS, variáveis de ambiente, documentação OpenAPI e execução conteinerizada.

Os dados são mantidos em memória para concentrar a atividade na integração full stack. Eles são recriados quando o backend reinicia.

---

## Funcionalidades

| Funcionalidade                    | Descrição                                                                                                 |
| --------------------------------- | --------------------------------------------------------------------------------------------------------- |
| **Dashboard**                     | Exibe indicadores de projetos, tarefas, itens concluídos, atrasos e atividades recentes                   |
| **Projetos**                      | Permite consultar, cadastrar, editar e excluir projetos, bloqueando a exclusão enquanto houver tarefa não concluída |
| **Cadastro e edição de projetos** | Disponibiliza formulários em páginas próprias para criar ou atualizar projetos                            |
| **Quadro de tarefas**             | Organiza as tarefas nas colunas Backlog, Em andamento, Revisão e Concluído                                |
| **Tabela de tarefas**             | Apresenta as tarefas em formato tabular, com projeto, responsável, prioridade, prazo, estimativa e status |
| **Alternância de visualização**   | Permite escolher entre as visualizações Quadro e Tabela sem realizar uma nova consulta                    |
| **Gerenciamento de tarefas**      | Permite cadastrar, consultar, editar e excluir tarefas                                                    |
| **Cadastro e edição de tarefas**  | Disponibiliza formulários em páginas próprias para criar ou atualizar tarefas                             |
| **Alteração de status**           | Permite atualizar o status das tarefas pelo quadro ou diretamente pela tabela                             |
| **Histórico de status**           | Exibe em um modal o histórico de mudanças de status de uma tarefa, acessível pelo quadro ou pela tabela   |
| **Menu de ações**                 | Reúne as opções de editar, ver histórico e excluir em um menu disponível em cada linha da tabela          |
| **Filtros**                       | Permite filtrar tarefas por projeto, status, prioridade, responsável e texto                              |
| **Equipe**                        | Cadastra, edita e exclui integrantes, com cargo escolhido em lista e bloqueio de exclusão por vínculo     |
| **Arraste no quadro**             | Move tarefas entre colunas arrastando o card, com indicação do ponto de queda antes de soltar             |
| **Ordenação manual**              | Permite ordenar tarefas de mesma prioridade dentro da coluna, e a ordem é gravada na API                  |
| **Confirmação de exclusão**       | Pede confirmação em um modal próprio antes de excluir projeto, tarefa ou colaborador                      |
| **Tema escuro**                   | Alterna entre tema claro e escuro, com a preferência salva no navegador                                   |
| **Validação**                     | Verifica campos obrigatórios, datas, referências e nomes duplicados                                       |
| **Tratamento de erros**           | Apresenta na interface as mensagens de erro recebidas da API                                              |
| **Interface responsiva**          | Adapta páginas, filtros, tabelas e menus a diferentes larguras de tela                                    |
| **Swagger**                       | Permite explorar e executar os endpoints da API                                                           |
| **Health checks**                 | Informa a disponibilidade do frontend e do backend                                                        |
| **Docker Compose**                | Compila e executa toda a solução com um único comando                                                     |

---

## Arquitetura

```text
Usuário
  |
Navegador em http://localhost:5173
  |
  +-- Frontend React
  |     +-- Vite no desenvolvimento
  |     +-- Nginx no container
  |
  +-- HTTP e JSON
        |
        +-- API ASP.NET Core em http://localhost:5200
              +-- Controllers e DTOs
              +-- WorkspaceService
              +-- Dados em memória
              +-- Middleware de erros
              +-- Swagger e health check
```

O navegador consome diretamente a URL pública da API definida em `VITE_API_URL`. A API permite a origem do frontend por meio da configuração de CORS.

A explicação detalhada, o diagrama e as decisões técnicas estão em [arquitetura.md](arquitetura.md).

---

## Menu de comandos

O `Makefile` reúne as operações mais frequentes do projeto. Para abrir o menu interativo, execute:

```bash
make menu
```

Também é possível chamar cada operação diretamente:

| Comando         | Finalidade                                                       |
| --------------- | ---------------------------------------------------------------- |
| `make setup`    | Verifica as ferramentas, cria o `.env` e instala as dependências |
| `make build`    | Compila o backend e o frontend                                   |
| `make test`     | Executa os testes automatizados do backend e do frontend         |
| `make up`       | Compila e inicia a aplicação com Docker Compose                  |
| `make down`     | Encerra os containers                                            |
| `make status`   | Exibe o estado dos containers                                    |
| `make logs`     | Acompanha os logs da aplicação                                   |
| `make health`   | Consulta os health checks do backend e do frontend               |
| `make validate` | Executa testes, builds, auditoria e validação do Compose         |
| `make report`   | Compila o relatório de desenvolvimento em PDF                    |

Use `make help` para consultar a lista completa.

---

## Como executar com Docker

### Requisitos

- Docker Engine 24 ou superior
- Docker Compose 2.20 ou superior

### Iniciar a aplicação

```bash
cp .env.example .env
docker compose up --build -d
docker compose ps
```

O frontend aguarda o health check do backend antes de iniciar.

### Acompanhar os logs

```bash
docker compose logs --follow
```

### Encerrar

```bash
docker compose down
```

---

## Como executar localmente

### Requisitos

- .NET SDK 8
- Node.js 20.19 ou superior
- npm 10 ou superior

### Backend

```bash
cd backend
dotnet restore OrbitBoard.Api.sln
dotnet run --project OrbitBoard.Api
```

### Frontend

Em outro terminal:

```bash
cd frontend
cp .env.example .env
npm install
npm run dev
```

---

## URLs de acesso

| Serviço                  | URL                           |
| ------------------------ | ----------------------------- |
| Frontend                 | http://localhost:5173         |
| API                      | http://localhost:5200         |
| Swagger                  | http://localhost:5200/swagger |
| Health check do backend  | http://localhost:5200/health  |
| Health check do frontend | http://localhost:5173/health  |

---

## Rotas do frontend

| Rota                 | Finalidade                           |
| -------------------- | ------------------------------------ |
| `/`                  | Redireciona para o dashboard         |
| `/dashboard`         | Exibe o dashboard                    |
| `/projects`          | Lista os projetos                    |
| `/projects/new`      | Cadastra um projeto                  |
| `/projects/:id/edit` | Edita um projeto                     |
| `/tasks`             | Exibe as tarefas em quadro ou tabela |
| `/tasks/new`         | Cadastra uma tarefa                  |
| `/tasks/:id/edit`    | Edita uma tarefa                     |
| `/team`              | Exibe e gerencia os integrantes      |
| `/team/new`          | Cadastra um colaborador              |
| `/team/:id/edit`     | Edita um colaborador                 |

---

## API REST

| Método   | Endpoint                 | Descrição                           |
| -------- | ------------------------ | ----------------------------------- |
| `GET`    | `/health`                | Verifica a saúde da API             |
| `GET`    | `/api/dashboard`         | Retorna métricas e tarefas recentes |
| `GET`    | `/api/projects`          | Lista projetos                      |
| `GET`    | `/api/projects/{id}`     | Consulta um projeto                 |
| `POST`   | `/api/projects`          | Cria um projeto                     |
| `PUT`    | `/api/projects/{id}`     | Atualiza um projeto                 |
| `DELETE` | `/api/projects/{id}`     | Exclui projeto sem tarefa pendente  |
| `GET`    | `/api/tasks`             | Lista e filtra tarefas              |
| `GET`    | `/api/tasks/{id}`        | Consulta uma tarefa                 |
| `POST`   | `/api/tasks`             | Cria uma tarefa                     |
| `PUT`    | `/api/tasks/{id}`        | Atualiza uma tarefa                 |
| `PATCH`  | `/api/tasks/{id}/status` | Altera somente o status             |
| `PATCH`  | `/api/tasks/{id}/position` | Move a tarefa de coluna e posição |
| `DELETE` | `/api/tasks/{id}`        | Exclui uma tarefa                   |
| `GET`    | `/api/tasks/{id}/history` | Lista o histórico de status de uma tarefa |
| `GET`    | `/api/team-members`      | Lista integrantes disponíveis       |
| `POST`   | `/api/team-members`      | Cadastra um integrante              |
| `PUT`    | `/api/team-members/{id}` | Atualiza um integrante              |
| `DELETE` | `/api/team-members/{id}` | Exclui integrante sem vínculo       |

Os filtros e os exemplos de JSON estão documentados em [contrato-api.md](contrato-api.md).

---

## Variáveis de ambiente

Copie `.env.example` para `.env` antes de usar o Compose.

| Variável              | Padrão                  | Finalidade                              |
| --------------------- | ----------------------- | --------------------------------------- |
| `BACKEND_PORT`        | `5200`                  | Porta da API no computador local        |
| `FRONTEND_PORT`       | `5173`                  | Porta da interface no computador local  |
| `VITE_API_URL`        | `http://localhost:5200` | URL pública da API usada pelo navegador |
| `CORS_ALLOWED_ORIGIN` | `http://localhost:5173` | Origem autorizada a consumir a API      |

O `.env` local não deve ser enviado ao Git. Apenas `.env.example` faz parte do repositório.

---

## Estrutura do projeto

```text
orbit-board-equipe-01/
├── backend/
│   ├── Dockerfile
│   ├── OrbitBoard.Api.sln
│   └── OrbitBoard.Api/
├── frontend/
│   ├── Dockerfile
│   ├── nginx.conf
│   └── src/
├── docs/
│   ├── assets/
│   ├── evidencias/
│   │   ├── capturas/
│   │   ├── relatorio-desenvolvimento-equipe01.pdf
│   │   └── relatorio-desenvolvimento-equipe01.tex
│   ├── aplicacao.md
│   ├── arquitetura.md
│   ├── contrato-api.md
│   ├── contribuicoes.md
│   ├── evidencias-testes.md
│   ├── fluxo-git.md
│   └── registro-ajustes.md
├── testes-automatizados/      # suítes de UI e API, evidências e relatório (Entrega Única)
├── .env.example
├── .gitignore
├── Makefile
├── docker-compose.yml
└── README.mdx
```

---

## Testes e evidências do desenvolvimento

O roteiro inclui execução dos containers, dashboard, Swagger, health checks, criação e filtro de dados, alteração de status, conflitos, histórico, arraste, gestão da equipe, tema escuro, indisponibilidade da API e logs.

| Documento                                                                              | Conteúdo                                                                |
| -------------------------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| [Evidências e testes](evidencias-testes.md)                                       | Cenários, resultados esperados e nomes das capturas                     |
| [Catálogo de capturas](evidencias/capturas/README.md)                             | Nomes padronizados e conteúdo esperado de cada imagem                   |
| [Relatório de desenvolvimento](evidencias/relatorio-desenvolvimento-equipe01.pdf) | Arquitetura, implementação, testes, evidências e apresentação da equipe |
| [Fonte do relatório](evidencias/relatorio-desenvolvimento-equipe01.tex)           | Documento LaTeX editável e preparado para receber as capturas           |
| [Registro de ajustes](registro-ajustes.md)                                        | Estado inicial, alterações e formas de validação                        |
| [Plano de contribuições](contribuicoes.md)                                        | Contribuições reais e MRs de cada integrante                            |
| [Fluxo Git](fluxo-git.md)                                                         | Regras das branches, commits e MRs                                      |

As 28 capturas registradas ficam em `docs/evidencias/capturas/` com os nomes definidos no catálogo. Execute `make report` sempre que uma evidência ou o texto do relatório mudar.

---

## Fluxo de contribuição

```bash
git switch develop
git pull origin develop
git switch -c feature/nome-da-atividade
```

Após a alteração:

```bash
git add .
git commit -m "feat(scope): describe the change"
git push -u origin feature/nome-da-atividade
```

Abra um MR da branch de trabalho para `develop` e peça a revisão de outro integrante. Depois de validar a versão integrada, abra outro MR de `develop` para `main`.

Não faça commits diretamente em `main` ou `develop`. O fluxo completo está em [fluxo-git.md](fluxo-git.md).

---

## Limitações

- Os dados são apagados quando a API reinicia.
- A aplicação não possui autenticação ou autorização.
- O frontend recebe a URL da API no momento do build.
- A solução foi projetada para fins didáticos e execução em uma única instância.
- O aviso atual de RSC do React Router permanece monitorado, mas esse modo não é usado pela SPA.

---

## Equipe de desenvolvimento

| Integrante                    | GitHub                                               | Contribuição real                                                                                     |
| ------------------------------ | ---------------------------------------------------- | ------------------------------------------------------------------------------------------------------ |
| Juliana Ballin Lima           | [@JulianaBallin](https://github.com/JulianaBallin)   | Fundação do projeto: containers, CI, Makefile, README inicial, documentação e relatório iniciais; revisão e integração dos MRs #1 a #11 |
| Allef Oliveira Ramos          | [@allef-oliveira](https://github.com/allef-oliveira) | Branding, rotas separadas de formulário, tabela de tarefas, tema escuro, histórico expansível e migração do README para MDX |
| Camila Félix dos Reis         | [@cawzkf](https://github.com/cawzkf)                 | Testes xUnit e de integração da API, regra de exclusão de projeto, arraste e ordenação manual do quadro, modal de confirmação e gestão de colaboradores      |
| Fernanda de Oliveira da Costa | [@nanda-costa](https://github.com/nanda-costa)       | Endpoint e testes do histórico de status, validação de enums e prazo de tarefas, e documentação do contrato da API |
| Pedro Henrique Oliveira Dias  | [@pedroddias-oss](https://github.com/pedroddias-oss) | Modal de histórico de status, testes automatizados do frontend, pipeline de testes, revisão dos READMEs e preservação de cargos personalizados |

O detalhamento completo, com os MRs de origem de cada contribuição, está em [contribuicoes.md](contribuicoes.md).
