# Plano de testes integrados — GRUP v1.4 RC1

Data de referência: 30/11/2026. Ambiente exclusivo DV. Estado: planejamento estrutural, não homologado.

## Objetivo e escopo
Validar o fluxo integrado de Formalização, Inclusão, Exclusão e Unificação de grupos Normal, Isolado e Gerencial, com os 100 PF e 100 PJ sintéticos compartilhados. Não executar HO. Rural e Câmbio pertencem à evolução da campanha específica do Motor, não a esta matriz integrada. Alçada e demais bypasses não são cobertos.

## Mudança de estratégia
A restrição de unicidade do Backend impede reutilizar o mesmo documento em solicitações distintas. RESTORE das tabelas não libera documentos no Backend. O plano reserva IDs distintos por rodada, inclusive entre lotes; documentos devem ser resolvidos somente no ambiente autorizado. A R02 reserva 89 PF e 89 PJ (incluindo bloqueados), em vez de quatro de cada tipo. Não alterar documentos cadastrais. Revalidar disponibilidade antes de cada envio; se a trava persistir entre rodadas, parar e solicitar liberação formal ou novas identidades. A massa de 200 não basta para toda a campanha sem liberação/reposição.

## Matriz e dimensionamento
| Rodada | Objetivo | Casos | Etapas | Candidatas | Bloqueadas | Segregadas | PF | PJ |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| R01 | Smoke test | 8 | 8 | 8 | 0 | 0 | 5 | 8 |
| R02 | Formalização | 63 | 64 | 58 | 3 | 3 | 89 | 89 |
| R03 | Inclusão | 41 | 41 | 38 | 1 | 2 | 16 | 24 |
| R04 | Exclusão | 40 | 40 | 35 | 5 | 0 | 8 | 46 |
| R05 | Unificação | 31 | 31 | 28 | 3 | 0 | 33 | 42 |
| R06 | Sequências | 16 | 32 | 12 | 0 | 20 | 7 | 12 |
| R07 | Integração | 18 | 21 | 11 | 4 | 6 | 5 | 17 |

217 casos / 237 etapas DV: 206 alocadas, das quais 190 candidatas e 16 bloqueadas; 31 segregadas. Candidata não significa autorização nem teste aprovado.

## Critérios de entrada
- Catálogo completo dos 200 cadastros conciliado entre as equipes; disponibilidade do Backend evidenciada.
- Preparador físico remapeado e validado (QSA, responsabilidade, grupos, componentes e cadastro); isolamento, contratos e baseline confirmados.
- Workflow e saída/efeitos/eventos validados; ambiente ocioso; autorização de execução DV.

## Procedimento e evidência
Preparar um caso por lote. Conferir pré-condições e IDs efetivos, reservar documentos, enviar no Frontend, registrar número de solicitação, aguardar Backend/Motor e consumidores, comparar decisão por componente e consolidada, conferir persistência/eventos/estado final e registrar evidência. Não presumir atomicidade da recusa. Sequências compatíveis devem preservar estado intermediário, código gerado e dependências; não restaurar entre passos. Se houver erro ou reuso, interromper e reconciliar; não excluir solicitações para contornar a restrição.

## Critérios de saída
Toda etapa liberada deve ter PASS/FAIL com evidência ou BLOCKED com motivo. Aprovação/reprovação do Motor não equivale a PASS/FAIL do teste. Uma negativa esperada pode ser PASS. Registrar decisão binária e validar efeitos técnicos separadamente. Sem evidência, NOT_RUN. Defeitos críticos de integridade, isolamento ou roteamento impedem encerramento. A cobertura das etapas segregadas será avaliada em testes exclusivos do Motor ou barreira de entrada autorizada, sem mudar identidades para simular cobertura.

## Status de entrega
Zero colisões de IDs por rodada na validação estrutural; CPFs/CNPJs reais de teste ainda não conciliados. Python/Spark/Backend NOT_RUN. Preparador físico e job executável pendentes. Os sete JSONs são referências de planejamento, não entradas prontas para job. O arquivo público não contém documentos cadastrais, código corporativo ou detalhes de conexão.
