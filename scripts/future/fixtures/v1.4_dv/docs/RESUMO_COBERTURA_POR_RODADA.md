# GRUP v1.4 RC1 — Resumo de cobertura por rodada

30/11/2026 • Exclusivamente DV • Planejamento, não homologado

Este documento resume os casos candidatos à execução integrada. A matriz detalhada permanece a referência para IDs alocados, pré-condições e resultados esperados. Candidatos exigem conciliação do catálogo, disponibilidade dos documentos, preparo físico e aceite. Bloqueados e segregados não devem ser submetidos pelo fluxo normal.

| Rodada | Foco | Casos candidatos | Etapas candidatas | Bloqueadas | Segregadas |
|---|---|---:|---:|---:|---:|
| R01 | Smoke Test | 8 | 8 | 0 | 0 |
| R02 | Formalização | 57 | 58 | 3 | 3 |
| R03 | Inclusão | 38 | 38 | 1 | 2 |
| R04 | Exclusão | 35 | 35 | 5 | 0 |
| R05 | Unificação | 28 | 28 | 3 | 0 |
| R06 | Sequências | 6 | 12 | 0 | 20 |
| R07 | Integração e persistência | 11 | 11 | 4 | 6 |
| Total | | 183 | 190 | 16 | 31 |

217 casos / 237 etapas no planejamento completo (18 casos segregados, 16 bloqueados). Intervalos de códigos são inclusivos.

## R01 — Smoke Test

8 casos / 8 etapas candidatas.

| Casos | O que será testado |
|---|---|
| F22 | Formalização de Isolado: uma PJ e uma PF |
| F06 | Formalização de Normal com composição insuficiente |
| I01 | Inclusão de PJ com QSA elegível |
| I10 | Inclusão de PF com CPF inválido |
| E26 | Exclusão de PJ baixada sem responsabilidade |
| E27 | Exclusão de PJ baixada com responsabilidade ativa |
| U02 | Unificação com controle comum |
| U04 | Unificação com primário Isolado e composição insuficiente |

**Bloqueados:** —.

**Segregados:** —.

## R02 — Formalização

57 casos / 58 etapas candidatas.

| Casos | O que será testado |
|---|---|
| F02–F05, F07–F16 | Composições de GE Normal, variando quantidades de PF e PJ |
| F18–F21, F23–F32 | Composições de GE Isolado |
| F34–F48 | Composições de GE Gerencial e limites da regra recuperada |
| FX01–FX05, FX07–FX08, FX12–FX13 | Elegibilidade cadastral, matriz/filial, vínculo existente e valores nulos |
| FX06, FX09, FX14 | QSA ausente/inconsistente e participação minoritária |
| FX10–FX11 | Propagação da recusa e geração de códigos distintos (FX11 tem dois pedidos) |

**Bloqueados:** B24–B26 — definir tipo do GE.

**Segregados:** F01, F17, F33 — pedido sem componentes.

## R03 — Inclusão

38 casos / 38 etapas candidatas.

| Casos | O que será testado |
|---|---|
| I02–I05, I17 | Inclusões de PF/PJ elegíveis, tipos distintos de GE e inclusão conjunta |
| I06–I09, B21–B23 | Vínculos existentes e restrições de composição |
| I11–I14, B05, B07–B13, IX01 | Validade cadastral, situação, matriz/filial, natureza e nulos |
| I15–I16, B01–B04, B14–B19, IX02 | QSA, controle societário, duplicidade de sócio e limites percentuais |

**Bloqueados:** B06 — ausência cadastral em ambiente compartilhado.

**Segregados:** I18, B35 — documento duplicado na solicitação.

## R04 — Exclusão

35 casos / 35 etapas candidatas.

| Casos | O que será testado |
|---|---|
| E01–E09 | Exclusão de PJ de grupos Normal e Isolado; conversão/cancelamento esperados |
| E10–E14 | Exclusão de PJ de Gerencial |
| E15–E20, E23–E24 | Exclusões PF, PJ e mistas; efeitos de composição |
| E21–E22 | Componente não pertencente ao grupo alvo |
| E25, E28, E30, EX01–EX04, B27–B29, B31 | Elegibilidade cadastral, responsabilidade ativa/inativa, histórico e decisões por componente |

**Bloqueados:** B30, B36 — revisar oráculos de responsabilidade; E29, EX05, B32 — confirmar troca de componente e destino.

**Segregados:** —.

## R05 — Unificação

28 casos / 28 etapas candidatas.

| Casos | O que será testado |
|---|---|
| U01, U03, U05–U09 | Combinações entre tipos de GE e composição do primário |
| U10–U14 | Controle comum, participação societária e limiares |
| U15–U17, UX04, UX09 | QSA ausente, incompleto, excedente ou inconsistente |
| U18–U20 | Migração de componentes, sobreposição e três grupos |
| U21, UX06 | Identificação/ausência do grupo primário e inversão de grupos |
| UX01–UX03, UX05 | Elegibilidade cadastral, matriz/filial e validade |
| UX07–UX08 | Controle comum e fronteira de participação |

**Bloqueados:** B20, B33, B34 — confirmar grupos secundários.

**Segregados:** —.

## R06 — Sequências

6 casos / 12 etapas candidatas.

| Casos | O que será testado |
|---|---|
| C02 | Formalização → Inclusão |
| C04 | Formalização → Unificação |
| C08 | Inclusão → Unificação |
| C09 | Exclusão → Formalização |
| C12 | Exclusão → Unificação |
| C14 | Unificação → Inclusão |

**Bloqueados:** —.

**Segregados:** C01, C03, C05–C07, C10–C11, C13, C15–C16 — reuso intencional entre pedidos.

## R07 — Integração e persistência

11 casos / 11 etapas candidatas.

| Casos | O que será testado |
|---|---|
| P01–P02 | Inicialização, decisão e motivo de retorno |
| P06 | Correlação e persistência da solicitação |
| P08–P12 | Seleção do primário, cancelamento, exclusão, inclusão e migração sem duplicidade |
| P13 | Reprocessamento da mesma solicitação, sem novo pedido |
| P17–P18 | Isolamento DV e retorno ponta a ponta |

**Bloqueados:** P03 — confirmar alvo; P07, P15–P16 — injeções autorizadas.

**Segregados:** P04, P05, P14 — reuso e concorrência entre pedidos.

## Regra operacional

Não reutilizar CPF/CNPJ entre solicitações distintas na mesma rodada. Preservar os passos de uma sequência, revalidar a disponibilidade antes de cada envio e não presumir liberação no Backend após RESTORE ou recusa. P13 é reprocessamento da mesma solicitação, não novo cadastramento. R02 tem 89 PF e 89 PJ reservados, incluindo bloqueados. A sequência dos códigos nesta síntese é temática; seguir a ordem e os lotes nos JSONs/matriz. Nenhum teste em HO. Nenhuma execução funcional comprovada.
