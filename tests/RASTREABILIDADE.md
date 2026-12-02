# Matriz de rastreabilidade

Gerada por `scripts/gerar_rastreabilidade.py` a partir do último resultado de execução.

## Suíte API

| Teste automatizado | Arquivo | Casos manuais ou requisitos | Tipo | Resultado |
|---|---|---|---|---|
| `test_create_project_returns_201_and_persists` | `functional/api/test_projects_api.py` | CT01, RF01 | Positivo | Aprovado |
| `test_create_project_with_due_date_before_start_returns_400` | `functional/api/test_projects_api.py` | NEW-01, RF01 | Negativo | Aprovado |
| `test_create_project_with_duplicate_name_ignoring_case_returns_409` | `functional/api/test_projects_api.py` | CT02, RF01, RF09 | Negativo | Aprovado |
| `test_create_project_with_unknown_owner_returns_400` | `functional/api/test_projects_api.py` | NEW-02, RF01 | Negativo | Aprovado |
| `test_delete_project_with_only_done_tasks_removes_tasks_in_cascade` | `functional/api/test_projects_api.py` | CT22, RF02, RF06 | Positivo | Aprovado |
| `test_delete_project_with_pending_task_returns_409_and_keeps_data` | `functional/api/test_projects_api.py` | CT21, RF02 | Negativo | Aprovado |
| `test_delete_project_without_tasks_returns_204` | `functional/api/test_projects_api.py` | CT23, RF02 | Positivo | Aprovado |
| `test_delete_unknown_project_returns_404` | `functional/api/test_projects_api.py` | CT24, RF02, RF09 | Negativo | Aprovado |
| `test_list_projects_returns_array_with_seed_data` | `functional/api/test_projects_api.py` | NEW-03, RF01 | Positivo | Aprovado |
| `test_project_name_length_boundaries[2-400]` | `functional/api/test_projects_api.py` | CT09, CT10, CT11, CT12, CT13, CT14, RF01 | Positivo | Aprovado |
| `test_project_name_length_boundaries[3-201]` | `functional/api/test_projects_api.py` | CT09, CT10, CT11, CT12, CT13, CT14, RF01 | Positivo | Aprovado |
| `test_project_name_length_boundaries[4-201]` | `functional/api/test_projects_api.py` | CT09, CT10, CT11, CT12, CT13, CT14, RF01 | Positivo | Aprovado |
| `test_project_name_length_boundaries[79-201]` | `functional/api/test_projects_api.py` | CT09, CT10, CT11, CT12, CT13, CT14, RF01 | Positivo | Aprovado |
| `test_project_name_length_boundaries[80-201]` | `functional/api/test_projects_api.py` | CT09, CT10, CT11, CT12, CT13, CT14, RF01 | Positivo | Aprovado |
| `test_project_name_length_boundaries[81-400]` | `functional/api/test_projects_api.py` | CT09, CT10, CT11, CT12, CT13, CT14, RF01 | Positivo | Aprovado |
| `test_update_project_changes_fields` | `functional/api/test_projects_api.py` | NEW-04, RF01 | Positivo | Aprovado |
| `test_create_task_for_unknown_project_is_rejected` | `functional/api/test_tasks_api.py` | CT04, RF05, RF09 | Negativo | Aprovado |
| `test_create_task_without_due_date_and_assignee` | `functional/api/test_tasks_api.py` | CT03, RF05, RF06 | Positivo | Aprovado |
| `test_delete_task_returns_204_and_removes_resource` | `functional/api/test_tasks_api.py` | NEW-10, RF05 | Positivo | Aprovado |
| `test_filters_return_the_intersection` | `functional/api/test_tasks_api.py` | CT05, RF07 | Positivo | Aprovado |
| `test_filters_without_match_return_empty_list` | `functional/api/test_tasks_api.py` | CT06, RF07 | Positivo | Aprovado |
| `test_get_unknown_task_returns_404` | `functional/api/test_tasks_api.py` | NEW-09, RF09 | Negativo | Aprovado |
| `test_move_task_updates_column_and_position` | `functional/api/test_tasks_api.py` | NEW-08, RF06 | Positivo | Aprovado |
| `test_search_filter_is_case_insensitive` | `functional/api/test_tasks_api.py` | NEW-05, RF07 | Positivo | Aprovado |
| `test_status_change_is_recorded_once_in_history` | `functional/api/test_tasks_api.py` | CT29, RF06 | Positivo | Aprovado |
| `test_status_change_with_invalid_value_returns_400` | `functional/api/test_tasks_api.py` | NEW-07, RF06, RF09 | Negativo | Aprovado |
| `test_task_estimated_hours_boundaries[0h-400h]` | `functional/api/test_tasks_api.py` | CT15, CT16, CT17, CT18, CT19, CT20, RF05 | Positivo | Aprovado |
| `test_task_estimated_hours_boundaries[199h-201h]` | `functional/api/test_tasks_api.py` | CT15, CT16, CT17, CT18, CT19, CT20, RF05 | Positivo | Aprovado |
| `test_task_estimated_hours_boundaries[1h-201h]` | `functional/api/test_tasks_api.py` | CT15, CT16, CT17, CT18, CT19, CT20, RF05 | Positivo | Aprovado |
| `test_task_estimated_hours_boundaries[200h-201h]` | `functional/api/test_tasks_api.py` | CT15, CT16, CT17, CT18, CT19, CT20, RF05 | Positivo | Aprovado |
| `test_task_estimated_hours_boundaries[201h-400h]` | `functional/api/test_tasks_api.py` | CT15, CT16, CT17, CT18, CT19, CT20, RF05 | Positivo | Aprovado |
| `test_task_estimated_hours_boundaries[2h-201h]` | `functional/api/test_tasks_api.py` | CT15, CT16, CT17, CT18, CT19, CT20, RF05 | Positivo | Aprovado |
| `test_update_task_changes_fields` | `functional/api/test_tasks_api.py` | NEW-06, RF05 | Positivo | Aprovado |
| `test_create_member_generates_initials` | `functional/api/test_team_members_api.py` | CT07, RF03 | Positivo | Aprovado |
| `test_create_member_with_duplicate_email_ignoring_case_returns_409` | `functional/api/test_team_members_api.py` | CT08, RF03, RF09 | Negativo | Aprovado |
| `test_create_member_with_invalid_field_returns_400[email-sem-arroba]` | `functional/api/test_team_members_api.py` | NEW-11, RF03, RF09 | Negativo | Aprovado |
| `test_create_member_with_invalid_field_returns_400[name-ab]` | `functional/api/test_team_members_api.py` | NEW-11, RF03, RF09 | Negativo | Aprovado |
| `test_create_member_with_invalid_field_returns_400[role-x]` | `functional/api/test_team_members_api.py` | NEW-11, RF03, RF09 | Negativo | Aprovado |
| `test_dashboard_counts_new_overdue_task` | `functional/api/test_team_members_api.py` | CT30, RF08 | Positivo | Aprovado |
| `test_delete_member_with_links_returns_409_with_counts` | `functional/api/test_team_members_api.py` | CT25, CT26, CT27, RF04 | Negativo | Aprovado |
| `test_delete_member_without_links_returns_204` | `functional/api/test_team_members_api.py` | CT28, RF04 | Positivo | Aprovado |
| `test_delete_unknown_member_returns_404` | `functional/api/test_team_members_api.py` | NEW-13, RF04, RF09 | Negativo | Aprovado |
| `test_health_check_reports_healthy` | `functional/api/test_team_members_api.py` | NEW-14, RF09 | Positivo | Aprovado |
| `test_update_member_keeps_own_email_and_recalculates_initials` | `functional/api/test_team_members_api.py` | NEW-12, RF03 | Positivo | Aprovado |

## Suíte UI

| Teste automatizado | Arquivo | Casos manuais ou requisitos | Tipo | Resultado |
|---|---|---|---|---|
| `test_dashboard_indicators_match_the_api` | `functional/ui/test_dashboard_ui.py` | CT30, RF08 | Positivo | Aprovado |
| `test_theme_toggle_persists_after_reload` | `functional/ui/test_dashboard_ui.py` | NEW-15, RF08 | Positivo | Aprovado |
| `test_delete_is_blocked_for_project_with_pending_task` | `functional/ui/test_project_flow_ui.py` | CT21, RF02 | Negativo | Aprovado |
| `test_user_cannot_create_duplicate_project_name` | `functional/ui/test_project_flow_ui.py` | CT02, RF01, RF09 | Negativo | Aprovado |
| `test_user_creates_project_and_sees_it_listed` | `functional/ui/test_project_flow_ui.py` | CT01, RF01 | Positivo | Aprovado |
| `test_user_deletes_project_without_tasks_after_confirmation` | `functional/ui/test_project_flow_ui.py` | CT23, RF02 | Positivo | Aprovado |
| `test_filters_narrow_the_list_and_show_empty_state` | `functional/ui/test_task_flow_ui.py` | CT05, CT06, RF07 | Positivo | Aprovado |
| `test_status_change_moves_card_and_records_history` | `functional/ui/test_task_flow_ui.py` | CT29, RF06 | Positivo | Aprovado |
| `test_user_creates_task_that_starts_in_backlog` | `functional/ui/test_task_flow_ui.py` | CT03, RF05, RF06 | Positivo | Aprovado |
| `test_user_deletes_task_after_confirmation_and_can_cancel` | `functional/ui/test_task_flow_ui.py` | NEW-10, RF05 | Positivo | Aprovado |
| `test_user_drags_card_to_another_column` | `functional/ui/test_task_flow_ui.py` | NEW-08, RF06 | Positivo | Aprovado |
| `test_delete_is_blocked_for_member_linked_to_project_and_task` | `functional/ui/test_team_flow_ui.py` | CT25, CT26, CT27, RF04 | Negativo | Aprovado |
| `test_duplicate_email_is_rejected_with_message` | `functional/ui/test_team_flow_ui.py` | CT08, RF03, RF09 | Negativo | Aprovado |
| `test_user_deletes_member_without_links` | `functional/ui/test_team_flow_ui.py` | CT28, RF04 | Positivo | Aprovado |
| `test_user_registers_member_and_sees_generated_initials` | `functional/ui/test_team_flow_ui.py` | CT07, RF03 | Positivo | Aprovado |

## Cobertura dos casos manuais da Entrega 1

| Caso | Descrição | Coberto por |
|---|---|---|
| CT01 | Criar projeto com todas as entradas válidas | `API: test_create_project_returns_201_and_persists`<br>`UI: test_user_creates_project_and_sees_it_listed` |
| CT02 | Recusar nome de projeto duplicado ignorando caixa | `API: test_create_project_with_duplicate_name_ignoring_case_returns_409`<br>`UI: test_user_cannot_create_duplicate_project_name` |
| CT03 | Criar tarefa sem prazo e sem responsável | `API: test_create_task_without_due_date_and_assignee`<br>`UI: test_user_creates_task_that_starts_in_backlog` |
| CT04 | Recusar tarefa ligada a projeto inexistente | `API: test_create_task_for_unknown_project_is_rejected` |
| CT05 | Retornar tarefa na interseção de filtros | `API: test_filters_return_the_intersection`<br>`UI: test_filters_narrow_the_list_and_show_empty_state` |
| CT06 | Retornar lista vazia para combinação sem correspondência | `API: test_filters_without_match_return_empty_list`<br>`UI: test_filters_narrow_the_list_and_show_empty_state` |
| CT07 | Cadastrar integrante válido e gerar iniciais | `API: test_create_member_generates_initials`<br>`UI: test_user_registers_member_and_sees_generated_initials` |
| CT08 | Recusar email repetido ignorando caixa | `API: test_create_member_with_duplicate_email_ignoring_case_returns_409`<br>`UI: test_duplicate_email_is_rejected_with_message` |
| CT09 | Recusar nome de projeto com 2 caracteres | `API: test_project_name_length_boundaries[2-400]`<br>`API: test_project_name_length_boundaries[3-201]`<br>`API: test_project_name_length_boundaries[4-201]`<br>`API: test_project_name_length_boundaries[79-201]`<br>`API: test_project_name_length_boundaries[80-201]`<br>`API: test_project_name_length_boundaries[81-400]` |
| CT10 | Aceitar nome de projeto com 3 caracteres | `API: test_project_name_length_boundaries[2-400]`<br>`API: test_project_name_length_boundaries[3-201]`<br>`API: test_project_name_length_boundaries[4-201]`<br>`API: test_project_name_length_boundaries[79-201]`<br>`API: test_project_name_length_boundaries[80-201]`<br>`API: test_project_name_length_boundaries[81-400]` |
| CT11 | Aceitar nome de projeto com 4 caracteres | `API: test_project_name_length_boundaries[2-400]`<br>`API: test_project_name_length_boundaries[3-201]`<br>`API: test_project_name_length_boundaries[4-201]`<br>`API: test_project_name_length_boundaries[79-201]`<br>`API: test_project_name_length_boundaries[80-201]`<br>`API: test_project_name_length_boundaries[81-400]` |
| CT12 | Aceitar nome de projeto com 79 caracteres | `API: test_project_name_length_boundaries[2-400]`<br>`API: test_project_name_length_boundaries[3-201]`<br>`API: test_project_name_length_boundaries[4-201]`<br>`API: test_project_name_length_boundaries[79-201]`<br>`API: test_project_name_length_boundaries[80-201]`<br>`API: test_project_name_length_boundaries[81-400]` |
| CT13 | Aceitar nome de projeto com 80 caracteres | `API: test_project_name_length_boundaries[2-400]`<br>`API: test_project_name_length_boundaries[3-201]`<br>`API: test_project_name_length_boundaries[4-201]`<br>`API: test_project_name_length_boundaries[79-201]`<br>`API: test_project_name_length_boundaries[80-201]`<br>`API: test_project_name_length_boundaries[81-400]` |
| CT14 | Recusar nome de projeto com 81 caracteres | `API: test_project_name_length_boundaries[2-400]`<br>`API: test_project_name_length_boundaries[3-201]`<br>`API: test_project_name_length_boundaries[4-201]`<br>`API: test_project_name_length_boundaries[79-201]`<br>`API: test_project_name_length_boundaries[80-201]`<br>`API: test_project_name_length_boundaries[81-400]` |
| CT15 | Recusar estimativa de 0 horas | `API: test_task_estimated_hours_boundaries[0h-400h]`<br>`API: test_task_estimated_hours_boundaries[199h-201h]`<br>`API: test_task_estimated_hours_boundaries[1h-201h]`<br>`API: test_task_estimated_hours_boundaries[200h-201h]`<br>`API: test_task_estimated_hours_boundaries[201h-400h]`<br>`API: test_task_estimated_hours_boundaries[2h-201h]` |
| CT16 | Aceitar estimativa de 1 hora | `API: test_task_estimated_hours_boundaries[0h-400h]`<br>`API: test_task_estimated_hours_boundaries[199h-201h]`<br>`API: test_task_estimated_hours_boundaries[1h-201h]`<br>`API: test_task_estimated_hours_boundaries[200h-201h]`<br>`API: test_task_estimated_hours_boundaries[201h-400h]`<br>`API: test_task_estimated_hours_boundaries[2h-201h]` |
| CT17 | Aceitar estimativa de 2 horas | `API: test_task_estimated_hours_boundaries[0h-400h]`<br>`API: test_task_estimated_hours_boundaries[199h-201h]`<br>`API: test_task_estimated_hours_boundaries[1h-201h]`<br>`API: test_task_estimated_hours_boundaries[200h-201h]`<br>`API: test_task_estimated_hours_boundaries[201h-400h]`<br>`API: test_task_estimated_hours_boundaries[2h-201h]` |
| CT18 | Aceitar estimativa de 199 horas | `API: test_task_estimated_hours_boundaries[0h-400h]`<br>`API: test_task_estimated_hours_boundaries[199h-201h]`<br>`API: test_task_estimated_hours_boundaries[1h-201h]`<br>`API: test_task_estimated_hours_boundaries[200h-201h]`<br>`API: test_task_estimated_hours_boundaries[201h-400h]`<br>`API: test_task_estimated_hours_boundaries[2h-201h]` |
| CT19 | Aceitar estimativa de 200 horas | `API: test_task_estimated_hours_boundaries[0h-400h]`<br>`API: test_task_estimated_hours_boundaries[199h-201h]`<br>`API: test_task_estimated_hours_boundaries[1h-201h]`<br>`API: test_task_estimated_hours_boundaries[200h-201h]`<br>`API: test_task_estimated_hours_boundaries[201h-400h]`<br>`API: test_task_estimated_hours_boundaries[2h-201h]` |
| CT20 | Recusar estimativa de 201 horas | `API: test_task_estimated_hours_boundaries[0h-400h]`<br>`API: test_task_estimated_hours_boundaries[199h-201h]`<br>`API: test_task_estimated_hours_boundaries[1h-201h]`<br>`API: test_task_estimated_hours_boundaries[200h-201h]`<br>`API: test_task_estimated_hours_boundaries[201h-400h]`<br>`API: test_task_estimated_hours_boundaries[2h-201h]` |
| CT21 | Bloquear exclusão de projeto com tarefa pendente | `API: test_delete_project_with_pending_task_returns_409_and_keeps_data`<br>`UI: test_delete_is_blocked_for_project_with_pending_task` |
| CT22 | Excluir projeto com tarefas concluídas em cascata | `API: test_delete_project_with_only_done_tasks_removes_tasks_in_cascade` |
| CT23 | Excluir projeto sem tarefas | `API: test_delete_project_without_tasks_returns_204`<br>`UI: test_user_deletes_project_without_tasks_after_confirmation` |
| CT24 | Responder ausência ao excluir projeto inexistente | `API: test_delete_unknown_project_returns_404` |
| CT25 | Bloquear exclusão de integrante com dois tipos de vínculo | `API: test_delete_member_with_links_returns_409_with_counts`<br>`UI: test_delete_is_blocked_for_member_linked_to_project_and_task` |
| CT26 | Bloquear exclusão de responsável por projeto sem tarefa | `API: test_delete_member_with_links_returns_409_with_counts`<br>`UI: test_delete_is_blocked_for_member_linked_to_project_and_task` |
| CT27 | Bloquear exclusão de integrante atribuído somente a tarefa | `API: test_delete_member_with_links_returns_409_with_counts`<br>`UI: test_delete_is_blocked_for_member_linked_to_project_and_task` |
| CT28 | Excluir integrante sem vínculos | `API: test_delete_member_without_links_returns_204`<br>`UI: test_user_deletes_member_without_links` |
| CT29 | Registrar somente transição real no histórico | `API: test_status_change_is_recorded_once_in_history`<br>`UI: test_status_change_moves_card_and_records_history` |
| CT30 | Atualizar indicadores após criar tarefa atrasada | `API: test_dashboard_counts_new_overdue_task`<br>`UI: test_dashboard_indicators_match_the_api` |

Casos manuais automatizados: **30 de 30**.

## Testes sem caso manual (novos requisitos)

| ID | Requisito | Coberto por |
|---|---|---|
| NEW-01 | Prazo do projeto anterior ao início é rejeitado (RF01) | `API: test_create_project_with_due_date_before_start_returns_400` |
| NEW-02 | Projeto com responsável inexistente é rejeitado (RF01) | `API: test_create_project_with_unknown_owner_returns_400` |
| NEW-03 | Listagem de projetos retorna a carga inicial (RF01) | `API: test_list_projects_returns_array_with_seed_data` |
| NEW-04 | Atualização de projeto (PUT) altera os campos (RF01) | `API: test_update_project_changes_fields` |
| NEW-05 | Busca textual de tarefas ignora caixa (RF07) | `API: test_search_filter_is_case_insensitive` |
| NEW-06 | Atualização de tarefa (PUT) altera os campos (RF05) | `API: test_update_task_changes_fields` |
| NEW-07 | Status de tarefa inválido é rejeitado (RF06) | `API: test_status_change_with_invalid_value_returns_400` |
| NEW-08 | Mover tarefa de coluna e posição (PATCH position) (RF06) | `API: test_move_task_updates_column_and_position`<br>`UI: test_user_drags_card_to_another_column` |
| NEW-09 | Consulta de tarefa inexistente retorna 404 (RF09) | `API: test_get_unknown_task_returns_404` |
| NEW-10 | Exclusão de tarefa com confirmação (RF05) | `API: test_delete_task_returns_204_and_removes_resource`<br>`UI: test_user_deletes_task_after_confirmation_and_can_cancel` |
| NEW-11 | Integrante com campo inválido é rejeitado (RF03) | `API: test_create_member_with_invalid_field_returns_400[email-sem-arroba]`<br>`API: test_create_member_with_invalid_field_returns_400[name-ab]`<br>`API: test_create_member_with_invalid_field_returns_400[role-x]` |
| NEW-12 | Atualização de integrante preserva o próprio email (RF03) | `API: test_update_member_keeps_own_email_and_recalculates_initials` |
| NEW-13 | Exclusão de integrante inexistente retorna 404 (RF04) | `API: test_delete_unknown_member_returns_404` |
| NEW-14 | Health check informa serviço saudável (RF09) | `API: test_health_check_reports_healthy` |
| NEW-15 | Tema escuro persiste após recarregar (RF08) | `UI: test_theme_toggle_persists_after_reload` |
