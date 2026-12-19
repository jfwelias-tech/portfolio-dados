# Registro técnico — Alô, Cidade!

**Escopo:** auditoria da base e análise temporal; a investigação sobre morcegos foi acrescentada posteriormente e seus resultados foram conferidos em SQL sobre a cópia CSV local. As consultas 06 e 07 ainda não foram reexecutadas no servidor MySQL original.

**Etapas executadas:** exportação dos dados para análise local; inspeção de 21 colunas; perfil de qualidade; investigação de repetição dos identificadores; comparação de classificações e respostas; validação de datas; identificação de espaços extras em `HORARIO`; consultas temporais e semanais; exportação de agregado do heatmap; validação de soma de 39.451 solicitações.

## Números conferidos

| Teste | Resultado |
|---|---:|
| Registros | 41.490 |
| Identificadores `id` diferentes | 41.490 |
| Solicitações (`SOLICITACAO`) distintas | 39.451 |
| Solicitações com mais de um registro | 2.030 |
| Registros integralmente redundantes exceto `id` | 372 |
| Solicitações repetidas com diferença em `RESPOSTA_FINAL` | 1.664 |
| Solicitações repetidas com diferença em `ORGAO_RESP` | 13 |
| `ORGAO` ausente (nulo ou em branco) | 16.875 |
| `BAIRRO_ASS` ausente | 71 |
| Datas convertidas | 41.490 |
| Horários com espaços extras, válidos após `TRIM` | 41.490 |
| Combinações observadas no heatmap | 167 |
| Soma de solicitações no heatmap | 39.451 |
| Solicitações distintas sobre morcegos | 95 |
| Bairros com solicitações sobre morcegos | 47 |

## Decisões e advertências

- **Granularidade:** utilizar solicitações distintas nas métricas de demanda temporal.
- **Versionamento:** manter diferentes respostas e informações de órgão para investigações administrativas; não eliminar todas as repetições indiscriminadamente.
- **Qualidade:** preparar datas e horários em SQL sem alterar a tabela original.
- **Visualização:** preencher com zero a combinação sábado às 04h que não possui observações no agregado; utilizar médias por dia observado para comparar dias da semana.
- **Pendente:** investigar caracteres incorretos e acentuação antes de padronizar categorias.
- **Limitações:** intervalo curto; dados descritivos; sem prova de causalidade nem avaliação de capacidade de atendimento.
- **Investigação sobre morcegos:** 95 solicitações distintas, 46 na Regional Matriz. A comparação territorial usa solicitações do 156 como denominador, não população ou presença de animais; ver [análise e ressalvas](../README.md#34--descoberta-específica-distribuição-de-solicitações-sobre-morcegos-na-cidade) e [consulta SQL](../sql/07_morcegos_geografia_horarios.sql).
- **Próximas investigações:** assuntos, subdivisões, bairros/regionais e órgãos responsáveis, com validação em SQL.
