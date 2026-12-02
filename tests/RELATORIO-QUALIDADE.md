# Relatório de qualidade

Consolida as métricas da Entrega Única, os defeitos encontrados e a análise crítica. Dados da execução de 1 a 2 de dezembro de 2026, branch `main`, aplicação em Docker Compose.

## 1. Métricas consolidadas

| Dimensão | Métrica | Valor | Evidência |
| --- | --- | --- | --- |
| Testes funcionais de API | Aprovados / total | 44 / 44 | [relatório HTML](evidencias/api/relatorio.html), [JUnit](evidencias/api/junit.xml) |
| Testes funcionais de UI | Aprovados / total | 15 / 15 | [relatório HTML](evidencias/ui/relatorio.html), [JUnit](evidencias/ui/junit.xml) |
| Rastreabilidade | Casos manuais automatizados | 30 / 30 (CT01 a CT30) | [RASTREABILIDADE.md](RASTREABILIDADE.md) |
| Cenários negativos | Testes negativos | 18 (14 de API e 4 de UI) | [resultados da API](evidencias/api/resultados.json) e [da UI](evidencias/ui/resultados.json) |
| Estabilidade | Execuções consecutivas sem falha | 3, incluindo paralelo com `-n 2` | Relatório em PDF, seção Evidências |
| Unidade das ferramentas (Python) | Testes / cobertura | 35 / 100% de instruções e ramos | [cobertura.txt](evidencias/unitarios/python/cobertura.txt) |
| Unidade do frontend (vitest) | Testes / cobertura | 131 / 95,27% de instruções | [frontend-cobertura.txt](evidencias/unitarios/frontend-cobertura.txt) |
| Mutation testing (mutmut) | Mutantes mortos | 51 / 51 (100%) | [estatísticas](evidencias/mutation/mutmut-estatisticas.json) |
| Tempo de execução | Funcionais completos | cerca de 8 s | Relatórios HTML |

## 2. Defeitos encontrados

### 2.1 Aplicação (OrbitBoard)

Nenhum defeito funcional foi confirmado na aplicação. A varredura exploratória da API, além dos 59 testes, exercitou 19 entradas de borda sem encontrar divergência do contrato:

| Entrada explorada | Resposta observada | Avaliação |
| --- | --- | --- |
| Nome de projeto, descrição ou título de tarefa só com espaços | 400 | Conforme |
| Nome de integrante só com espaços | 400 | Conforme |
| Nome de projeto com espaços externos já existente | 409 | Conforme (comparação após `Trim`) |
| Status numérico fora do enum (99) | 400 | Conforme |
| Atualização de tarefa com projeto inexistente | 404 | Conforme |
| Posição negativa na movimentação | 400 | Conforme |
| Corpo vazio e JSON malformado | 400 | Conforme |
| Email com 121 caracteres | 400 | Conforme |
| Prazo de tarefa anterior ao início do projeto | 400 | Conforme |
| Identificador que não é UUID na rota | 404 | Conforme ao contrato de rota |
| Filtro de status inexistente | 400 | Conforme |

Observações de design, sem classificação como defeito:

| Observação | Status |
| --- | --- |
| Busca textual só com espaços retorna todas as tarefas (o termo é descartado) | Aceita. Comportamento coerente com a busca vazia |
| Posição acima do tamanho da coluna (99999) é normalizada pela reindexação | Aceita. Evita lacunas na ordem |
| Dados em memória e sem autenticação | Limitação conhecida e documentada no README da aplicação |

### 2.2 Suítes de teste e ferramentas (encontrados e corrigidos durante o desenvolvimento)

| ID | Defeito | Causa | Correção | Status |
| --- | --- | --- | --- | --- |
| T-01 | Teste do dashboard falhava ao criar tarefa atrasada | Prazo da tarefa não pode ser anterior ao início do projeto (regra da API) | Projeto de teste criado com início 10 dias antes | Corrigido |
| T-02 | Asserções de mensagem de duplicidade reprovavam | Texto esperado diferia do retornado (`esse nome`, `esse email`) | Mensagens alinhadas ao contrato observado | Corrigido |
| T-03 | Confirmação de exclusão de tarefa não encontrava o botão | Rótulo real é `Excluir tarefa`, não `Excluir` | Seletor por papel e nome corretos | Corrigido |
| T-04 | Iniciais do integrante divergiam do esperado | O sufixo único no nome alterava a última palavra | Sufixo colado ao sobrenome | Corrigido |
| T-05 | Gerador do relatório não escapava `$`, `{`, `}`, `~`, `^` | Escape cobria só quatro caracteres | Escape em passada única, desenvolvido com TDD (ciclo 2) | Corrigido |
| T-06 | 4 mutantes sobreviveram na primeira rodada do mutmut (92,2%) | Faltavam testes para `short_name` com prefixo de classe e sem separador | Dois testes adicionados | Corrigido (100%) |
| T-07 | `dotnet test` não executa localmente | Runtime .NET 8 ausente na máquina de desenvolvimento | Execução delegada ao job de CI | Aberto (limitação do ambiente) |

## 3. Análise crítica

**Pontos fortes.** Os testes são independentes (dados próprios e limpeza), sem esperas fixas e com seletores por papel e rótulo. A rastreabilidade é gerada a partir dos marcadores, o que evita divergência entre código e documentação. A mutação nas ferramentas alcançou 100% depois de corrigir lacunas reais.

**Limitações.**
- A taxa de 100% de mutantes mortos vale apenas para o pacote de ferramentas (`tooling`). O código da aplicação não passou por mutation testing.
- Os testes de UI rodam somente em Chromium. Firefox e WebKit podem ser habilitados com `--browser`.
- Não há testes de carga, acessibilidade automatizada nem de segurança. O escopo da entrega é funcional.
- A ausência de defeitos de produto reflete a robustez da API, mas também o fato de a aplicação ser didática e de regras simples.
- O teste de arraste depende de eventos de ponteiro e é o mais sensível a mudanças de layout.

**Riscos e próximos passos.**
1. Executar a suíte em Firefox e WebKit no CI.
2. Aplicar mutation testing ao frontend (Stryker) e ao backend (Stryker.NET).
3. Adicionar verificação de acessibilidade com axe nos fluxos de UI.
4. Publicar a cobertura do backend com Coverlet no CI.
