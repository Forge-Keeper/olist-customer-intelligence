# Resumo de cobertura — DV v1.5

217 casos, 237 etapas; 174 casos integrados (181 etapas) e 43 casos de ensaio isolado (56 etapas). Cada rodada integrada possui recursos exclusivos, inclusive papéis auxiliares. Nenhuma submissão repetida na mesma rodada. Candidatos não estão liberados.

| Rodada | Objetivo | Casos | Etapas | PF reservadas | PJ reservadas |
|---|---|---:|---:|---:|---:|
| R01.01 | Smoke Test | 8 | 8 | 19 | 17 |
| R02.01 | Formalização | 42 | 43 | 81 | 79 |
| R02.02 | Formalização | 14 | 14 | 17 | 21 |
| R03.01 | Inclusão | 27 | 27 | 94 | 83 |
| R03.02 | Inclusão | 4 | 4 | 10 | 6 |
| R04.01 | Exclusão | 13 | 13 | 44 | 27 |
| R04.02 | Exclusão | 3 | 3 | 13 | 11 |
| R04.03 | Exclusão | 2 | 2 | 7 | 7 |
| R04.04 | Exclusão | 1 | 1 | 4 | 5 |
| R04.05 | Exclusão | 2 | 2 | 9 | 6 |
| R04.06 | Exclusão | 2 | 2 | 7 | 7 |
| R04.07 | Exclusão | 2 | 2 | 6 | 6 |
| R04.08 | Exclusão | 1 | 1 | 3 | 3 |
| R04.09 | Exclusão | 2 | 2 | 7 | 4 |
| R04.10 | Exclusão | 2 | 2 | 6 | 4 |
| R04.11 | Exclusão | 2 | 2 | 2 | 8 |
| R04.12 | Exclusão | 2 | 2 | 2 | 4 |
| R05.01 | Unificação | 21 | 21 | 50 | 78 |
| R05.02 | Unificação | 7 | 7 | 14 | 18 |
| R06.01 | Sequências | 6 | 12 | 20 | 28 |
| R07.01 | Integração | 11 | 11 | 31 | 36 |
| T02.01 | Formalização — ensaio isolado | 7 | 7 | 4 | 4 |
| T03.01 | Inclusão — ensaio isolado | 10 | 10 | 31 | 32 |
| T04.01 | Exclusão — ensaio isolado | 6 | 6 | 24 | 12 |
| T05.01 | Unificação — ensaio isolado | 3 | 3 | 6 | 9 |
| T06.01 | Sequências — ensaio isolado | 10 | 20 | 29 | 38 |
| T07.01 | Integração — ensaio isolado | 7 | 10 | 22 | 26 |

## R01.01 — Smoke Test

| Caso | Objetivo | Resultado esperado por passo | Condição |
|---|---|---|---|
| E26 | CNPJ BAIXADA sem responsabilidade | APROVADO | Candidato; conferir gates |
| E27 | CNPJ BAIXADA mas com contrato aberto | REPROVADO | Candidato; conferir gates |
| I10 | CPF inválido; os demais atributos são válidos | REPROVADO | Candidato; conferir gates |
| I01 | PJ nova, QSA 100% com controladora PJ de referência | APROVADO | Candidato; conferir gates |
| U02 | Controle comum 50/50 em todas as PJs; conferir eventos e tipo final | APROVADO | Candidato; conferir gates |
| U04 | Primário Isolado não atende o requisito atual de >=2 PJ no próprio GE | REPROVADO | Candidato; conferir gates |
| F06 | valida_composicao_formalizacao | REPROVADO | Candidato; conferir gates |
| F22 | valida_composicao_formalizacao | APROVADO | Candidato; conferir gates |

## R02.01 — Formalização

| Caso | Objetivo | Resultado esperado por passo | Condição |
|---|---|---|---|
| FX05 | Natureza jurídica não permitida | REPROVADO | Candidato; conferir gates |
| FX10 | Propagação: uma PJ irregular recusa toda solicitação | REPROVADO | Candidato; conferir gates |
| FX03 | CNPJ inativo | REPROVADO | Candidato; conferir gates |
| FX08 | CPF com indicador inválido | REPROVADO | Candidato; conferir gates |
| FX11 | Duas solicitações de Formalização independentes devem produzir códigos distintos | APROVADO → APROVADO | Candidato; conferir gates |
| F16 | Uma ou mais PFs são minoritárias; composição também inválida | REPROVADO | Candidato; conferir gates |
| F32 | Uma ou mais PFs são minoritárias; composição também inválida | REPROVADO | Candidato; conferir gates |
| F48 | Uma ou mais PFs são minoritárias; composição também inválida | REPROVADO | Candidato; conferir gates |
| F12 | Uma ou mais PFs são minoritárias; composição também inválida | REPROVADO | Candidato; conferir gates |
| F13 | valida_composicao_formalizacao | REPROVADO | Candidato; conferir gates |
| F15 | valida_composicao_formalizacao | APROVADO | Candidato; conferir gates |
| F28 | Uma ou mais PFs são minoritárias; composição também inválida | REPROVADO | Candidato; conferir gates |
| F29 | valida_composicao_formalizacao | REPROVADO | Candidato; conferir gates |
| F31 | valida_composicao_formalizacao | REPROVADO | Candidato; conferir gates |
| F44 | Uma ou mais PFs são minoritárias; composição também inválida | REPROVADO | Candidato; conferir gates |
| F45 | Não há ramo de aprovação tipo 6 no código recuperado | REPROVADO | Candidato; conferir gates |
| F47 | Não há ramo de aprovação tipo 6 no código recuperado | REPROVADO | Candidato; conferir gates |
| FX01 | PJ já em GE ativo (910106) | REPROVADO | Candidato; conferir gates |
| B26 | Formalização com três PFs | REPROVADO | Candidato; conferir gates |
| F08 | Uma ou mais PFs são minoritárias; composição também inválida | REPROVADO | Candidato; conferir gates |
| F09 | valida_composicao_formalizacao | REPROVADO | Candidato; conferir gates |
| F11 | valida_composicao_formalizacao | APROVADO | Candidato; conferir gates |
| F14 | valida_composicao_formalizacao | APROVADO | Candidato; conferir gates |
| F24 | Uma ou mais PFs são minoritárias; composição também inválida | REPROVADO | Candidato; conferir gates |
| F25 | valida_composicao_formalizacao | REPROVADO | Candidato; conferir gates |
| F27 | valida_composicao_formalizacao | REPROVADO | Candidato; conferir gates |
| F30 | valida_composicao_formalizacao | REPROVADO | Candidato; conferir gates |
| F40 | Uma ou mais PFs são minoritárias; composição também inválida | REPROVADO | Candidato; conferir gates |
| F41 | Não há ramo de aprovação tipo 6 no código recuperado | REPROVADO | Candidato; conferir gates |
| F43 | Não há ramo de aprovação tipo 6 no código recuperado | REPROVADO | Candidato; conferir gates |
| F46 | Não há ramo de aprovação tipo 6 no código recuperado | REPROVADO | Candidato; conferir gates |
| FX07 | PF já ativa em GE de referência | REPROVADO | Candidato; conferir gates |
| F04 | Uma ou mais PFs são minoritárias; composição também inválida | REPROVADO | Candidato; conferir gates |
| F20 | Uma ou mais PFs são minoritárias; composição também inválida | REPROVADO | Candidato; conferir gates |
| F36 | Uma ou mais PFs são minoritárias; composição também inválida | REPROVADO | Candidato; conferir gates |
| F03 | valida_composicao_formalizacao | REPROVADO | Candidato; conferir gates |
| F19 | valida_composicao_formalizacao | REPROVADO | Candidato; conferir gates |
| F35 | Não há ramo de aprovação tipo 6 no código recuperado | REPROVADO | Candidato; conferir gates |
| B24 | Formalização sem PJ | REPROVADO | Candidato; conferir gates |
| F02 | valida_composicao_formalizacao | REPROVADO | Candidato; conferir gates |
| F18 | valida_composicao_formalizacao | REPROVADO | Candidato; conferir gates |
| F34 | Não há ramo de aprovação tipo 6 no código recuperado | REPROVADO | Candidato; conferir gates |

## R02.02 — Formalização

| Caso | Objetivo | Resultado esperado por passo | Condição |
|---|---|---|---|
| F05 | valida_composicao_formalizacao | REPROVADO | Candidato; conferir gates |
| F07 | valida_composicao_formalizacao | REPROVADO | Candidato; conferir gates |
| F10 | valida_composicao_formalizacao | APROVADO | Candidato; conferir gates |
| F21 | valida_composicao_formalizacao | REPROVADO | Candidato; conferir gates |
| F23 | valida_composicao_formalizacao | APROVADO | Candidato; conferir gates |
| F26 | valida_composicao_formalizacao | REPROVADO | Candidato; conferir gates |
| F37 | Não há ramo de aprovação tipo 6 no código recuperado | REPROVADO | Candidato; conferir gates |
| F39 | Não há ramo de aprovação tipo 6 no código recuperado | REPROVADO | Candidato; conferir gates |
| F42 | Não há ramo de aprovação tipo 6 no código recuperado | REPROVADO | Candidato; conferir gates |
| FX09 | CPF minoritário com 40% | REPROVADO | Candidato; conferir gates |
| B25 | Formalização sem PF | REPROVADO | Candidato; conferir gates |
| F38 | Não há ramo de aprovação tipo 6 no código recuperado | REPROVADO | Candidato; conferir gates |
| FX06 | QSA com soma 90% | REPROVADO | Candidato; conferir gates |
| FX14 | QSA não encontrado | REPROVADO | Candidato; conferir gates |

## R03.01 — Inclusão

| Caso | Objetivo | Resultado esperado por passo | Condição |
|---|---|---|---|
| I14 | Natureza jurídica fora da lista permitida no shared_rules | REPROVADO | Candidato; conferir gates |
| B12 | Natureza jurídica não permitida | REPROVADO | Candidato; conferir gates |
| I12 | PJ não ativa na Receita | REPROVADO | Candidato; conferir gates |
| B09 | CNPJ INAPTA | REPROVADO | Candidato; conferir gates |
| B10 | CNPJ BAIXADA | REPROVADO | Candidato; conferir gates |
| IX01 | PJ natureza permitida e QSA 100 | APROVADO | Candidato; conferir gates |
| B21 | CNPJ já está em 910101 | REPROVADO | Candidato; conferir gates |
| I08 | PJ pertence ao GE de referência | REPROVADO | Candidato; conferir gates |
| I15 | QSA soma 90% apenas no caso | REPROVADO | Candidato; conferir gates |
| I05 | PJ em Gerencial; regra permite PJ, eventos por tipo 6 pendentes | APROVADO | Candidato; conferir gates |
| I17 | Inclusão conjunta PJ+PF sem eventos duplicados | APROVADO | Candidato; conferir gates |
| B07 | CNPJ matriz e ativo; positivo base | APROVADO | Candidato; conferir gates |
| B14 | Empresa sem registro QSA | REPROVADO | Candidato; conferir gates |
| B15 | QSA soma 99,99% | REPROVADO | Candidato; conferir gates |
| B16 | QSA soma exatamente 100% | APROVADO | Candidato; conferir gates |
| B17 | QSA soma 100,01% | REPROVADO | Candidato; conferir gates |
| B18 | Sócio PJ controladora | APROVADO | Candidato; conferir gates |
| I03 | PJ nova em Isolado; confirmar conversão 5→1 | APROVADO | Candidato; conferir gates |
| I07 | PJ já pertence ao próprio GE | REPROVADO | Candidato; conferir gates |
| I09 | PF pertence ao GE de referência e possui 60% da PJ de referência | REPROVADO | Candidato; conferir gates |
| I06 | PF em tipo 6 apesar de ser majoritária | REPROVADO | Candidato; conferir gates |
| B23 | PF em Gerencial apesar do controle | REPROVADO | Candidato; conferir gates |
| B01 | CPF >=50% limite inclusivo | APROVADO | Candidato; conferir gates |
| B02 | CPF  de referência,99% | REPROVADO | Candidato; conferir gates |
| B03 | CPF  de referência,01% | APROVADO | Candidato; conferir gates |
| B04 | CPF  de referência% ausente do QSA | REPROVADO | Candidato; conferir gates |
| B22 | PF já está no próprio GE | REPROVADO | Candidato; conferir gates |

## R03.02 — Inclusão

| Caso | Objetivo | Resultado esperado por passo | Condição |
|---|---|---|---|
| I02 | PF majoritária 50% na PJ de referência | APROVADO | Candidato; conferir gates |
| IX02 | PF  de referência% em PJ de referência; isolando participação | APROVADO | Candidato; conferir gates |
| I04 | PF majoritária 50% em Isolado; manter tipo 5? | APROVADO | Candidato; conferir gates |
| I16 | PF participa com 40% na PJ de referência | REPROVADO | Candidato; conferir gates |

## R04.01 — Exclusão

| Caso | Objetivo | Resultado esperado por passo | Condição |
|---|---|---|---|
| E30 | PJ de referência recusada por contrato; PJ de referência elegível | REPROVADO | Candidato; conferir gates |
| E28 | CNPJ INAPTA e sem responsabilidade | APROVADO | Candidato; conferir gates |
| EX02 | PJ INAPTA e sem responsabilidade | APROVADO | Candidato; conferir gates |
| B27 | Contrato aberto bloqueia exclusão | REPROVADO | Candidato; conferir gates |
| EX04 | PJ BAIXADA com operação aberta | REPROVADO | Candidato; conferir gates |
| B31 | PJ ATIVA sem ação 2 | REPROVADO | Candidato; conferir gates |
| E25 | CNPJ ATIVA sem ação 2 e sem responsabilidade | REPROVADO | Candidato; conferir gates |
| EX03 | PJ ATIVA sem ação 2 | REPROVADO | Candidato; conferir gates |
| E16 | Excluir última PF de Normal | APROVADO | Candidato; conferir gates |
| E18 | Excluir PF de Gerencial | APROVADO | Candidato; conferir gates |
| E24 | Excluir duas PFs em snapshot com 2 PFs | APROVADO | Candidato; conferir gates |
| E15 | Excluir PF de grupo Normal | APROVADO | Candidato; conferir gates |
| E17 | Excluir PF de Isolado | APROVADO | Candidato; conferir gates |

## R04.02 — Exclusão

| Caso | Objetivo | Resultado esperado por passo | Condição |
|---|---|---|---|
| B28 | Ausência de contrato permite excluir PJ BAIXADA | APROVADO | Candidato; conferir gates |
| E22 | PJ pertence ao GE de referência | REPROVADO | Candidato; conferir gates |
| E10 | Gerencial com 3 PJ, remove uma | APROVADO | Candidato; conferir gates |

## R04.03 — Exclusão

| Caso | Objetivo | Resultado esperado por passo | Condição |
|---|---|---|---|
| EX01 | PJ BAIXADA e sem responsabilidade | APROVADO | Candidato; conferir gates |
| E11 | Gerencial com 3 PJ, remove duas | APROVADO | Candidato; conferir gates |

## R04.04 — Exclusão

| Caso | Objetivo | Resultado esperado por passo | Condição |
|---|---|---|---|
| E12 | Gerencial com 3 PJ, remove todas | APROVADO | Candidato; conferir gates |

## R04.05 — Exclusão

| Caso | Objetivo | Resultado esperado por passo | Condição |
|---|---|---|---|
| E13 | Gerencial com 2 PJ, remove uma | APROVADO | Candidato; conferir gates |
| E19 | Excluir PJ + PF simultaneamente | APROVADO | Candidato; conferir gates |

## R04.06 — Exclusão

| Caso | Objetivo | Resultado esperado por passo | Condição |
|---|---|---|---|
| E14 | Gerencial com 2 PJ, remove ambas | APROVADO | Candidato; conferir gates |
| E01 | Normal com 3 PJ, remove 1 PJ | APROVADO | Candidato; conferir gates |

## R04.07 — Exclusão

| Caso | Objetivo | Resultado esperado por passo | Condição |
|---|---|---|---|
| E02 | Normal com 3 PJ, remove 2; resta 1 PJ | APROVADO | Candidato; conferir gates |
| E21 | Componente livre não pertence ao GE | REPROVADO | Candidato; conferir gates |

## R04.08 — Exclusão

| Caso | Objetivo | Resultado esperado por passo | Condição |
|---|---|---|---|
| E03 | Normal com 3 PJ, remove todas | APROVADO | Candidato; conferir gates |

## R04.09 — Exclusão

| Caso | Objetivo | Resultado esperado por passo | Condição |
|---|---|---|---|
| E23 | Excluir ambas as PJs do Normal | APROVADO | Candidato; conferir gates |
| E04 | Normal com 2 PJ, remove uma | APROVADO | Candidato; conferir gates |

## R04.10 — Exclusão

| Caso | Objetivo | Resultado esperado por passo | Condição |
|---|---|---|---|
| E05 | Normal com 2 PJ, remove as duas | APROVADO | Candidato; conferir gates |
| E06 | Normal anômalo com 1 PJ, remove última | APROVADO | Candidato; conferir gates |

## R04.11 — Exclusão

| Caso | Objetivo | Resultado esperado por passo | Condição |
|---|---|---|---|
| E08 | Isolado anômalo com 2 PJs, remove uma | APROVADO | Candidato; conferir gates |
| E09 | Isolado anômalo com 2 PJ, remove ambas | APROVADO | Candidato; conferir gates |

## R04.12 — Exclusão

| Caso | Objetivo | Resultado esperado por passo | Condição |
|---|---|---|---|
| E07 | Isolado com 1 PJ, remove última | APROVADO | Candidato; conferir gates |
| E20 | Excluir grupo todo PJ+PF | APROVADO | Candidato; conferir gates |

## R05.01 — Unificação

| Caso | Objetivo | Resultado esperado por passo | Condição |
|---|---|---|---|
| UX02 | CNPJ INAPTA na unificação | REPROVADO | Candidato; conferir gates |
| UX05 | CPF do primário inválido | REPROVADO | Candidato; conferir gates |
| B34 | Unificação de três GEs, migração e parcialidade | REPROVADO | Candidato; conferir gates |
| B20 | Controle indireto PJ-PJ; sem PF comum demonstrada | REPROVADO | Candidato; conferir gates |
| B33 | Primário Isolado 1 PJ com composição exigida >=2 | REPROVADO | Candidato; conferir gates |
| U01 | Controle comum 50/50 em todas as PJs; conferir eventos e tipo final | APROVADO | Candidato; conferir gates |
| U20 | Unificação de três grupos com terceira PF potencialmente não elegível | REPROVADO | Candidato; conferir gates |
| U03 | Controle comum 50/50 em todas as PJs; conferir eventos e tipo final | APROVADO | Candidato; conferir gates |
| U07 | Controle comum 50/50 em todas as PJs; conferir eventos e tipo final | APROVADO | Candidato; conferir gates |
| U09 | Controle comum 50/50 em todas as PJs; conferir eventos e tipo final | APROVADO | Candidato; conferir gates |
| U06 | Primário Isolado não atende o requisito atual de >=2 PJ no próprio GE | REPROVADO | Candidato; conferir gates |
| U08 | Controle comum 50/50 em todas as PJs; conferir eventos e tipo final | APROVADO | Candidato; conferir gates |
| U10 | Apenas a PF primária controla todas as PJs | REPROVADO | Candidato; conferir gates |
| U11 | Duas PFs com 50% em todas as PJs | APROVADO | Candidato; conferir gates |
| U12 | PF primária 49,99% em uma PJ; não controla todas — QSA corrigido para alternância de controle: nenhuma PF possui >=50% em todas as PJs. | REPROVADO | Candidato; conferir gates |
| U13 | Sem controlador comum para todas as PJs | REPROVADO | Candidato; conferir gates |
| U14 | Dois controladores 50/50 | APROVADO | Candidato; conferir gates |
| U15 | QSA ausente de uma PJ | REPROVADO | Candidato; conferir gates |
| U16 | QSA 99% de uma PJ | REPROVADO | Candidato; conferir gates |
| U18 | Parcial: PF secundária não elegível | REPROVADO | Candidato; conferir gates |
| U19 | Sobreposição PJ de referência entre primário e secundário no snapshot | APROVADO | Candidato; conferir gates |

## R05.02 — Unificação

| Caso | Objetivo | Resultado esperado por passo | Condição |
|---|---|---|---|
| UX04 | Soma de QSA 99 na unificação | REPROVADO | Candidato; conferir gates |
| UX06 | Inversão de grupo primário passa a Isolado com 1 PJ | REPROVADO | Candidato; conferir gates |
| UX07 | Controle comum 50/50 em todas as PJs | APROVADO | Candidato; conferir gates |
| UX08 | PF primária 49,99 em uma PJ | REPROVADO | Candidato; conferir gates |
| UX09 | QSA nulo/ausente no enriquecimento | REPROVADO | Candidato; conferir gates |
| U05 | Primário Isolado não atende o requisito atual de >=2 PJ no próprio GE | REPROVADO | Candidato; conferir gates |
| U21 | Primário ausente; falha controlada — O código pode não rejeitar null propagado; a decisão deve ser definida pelo negócio. | REPROVADO | Candidato; conferir gates |

## R06.01 — Sequências

| Caso | Objetivo | Resultado esperado por passo | Condição |
|---|---|---|---|
| C09 | Exclusão → Formalização | APROVADO → APROVADO | Candidato; conferir gates |
| C12 | Exclusão → Unificação | APROVADO → REPROVADO | Candidato; conferir gates |
| C04 | Formalização → Unificação | APROVADO → REPROVADO | Candidato; conferir gates |
| C08 | Inclusão → Unificação | APROVADO → REPROVADO | Candidato; conferir gates |
| C14 | Unificação → Inclusão | APROVADO → APROVADO | Candidato; conferir gates |
| C02 | Formalização → Inclusão | APROVADO → APROVADO | Candidato; conferir gates |

## R07.01 — Integração

| Caso | Objetivo | Resultado esperado por passo | Condição |
|---|---|---|---|
| P10 | Excluir componente e preservar GE | APROVADO | Candidato; conferir gates |
| P09 | Cancelar grupo e componentes no consumidor | APROVADO | Candidato; conferir gates |
| P02 | Recusa preserva motivo e data do retorno | REPROVADO | Candidato; conferir gates |
| P08 | Seleção do primário em Unificação | APROVADO | Candidato; conferir gates |
| P11 | Adicionar PF+PJ, apenas um UPDATE de GE | APROVADO | Candidato; conferir gates |
| P01 | Campos de processamento começam em OK / mensagem vazia | APROVADO | Candidato; conferir gates |
| P06 | MERGE por _id e cSoltcAtdmt | APROVADO | Candidato; conferir gates |
| P13 | Reexecutar a mesma solicitação sem evento duplicado | APROVADO | Candidato; conferir gates |
| P17 | Roteamento exclusivamente DV sem acesso a ambiente produtivo | APROVADO | Candidato; conferir gates |
| P18 | Decisão correta na interface e bases persistidas | APROVADO | Candidato; conferir gates |
| P12 | Componente já presente no primário | APROVADO | Candidato; conferir gates |

## T02.01 — Formalização — ensaio isolado

| Caso | Objetivo | Resultado esperado por passo | Condição |
|---|---|---|---|
| F01 | valida_composicao_formalizacao | REPROVADO | Pedido vazio: teste de barreira sem submissão ao fluxo normal |
| F17 | valida_composicao_formalizacao | REPROVADO | Pedido vazio: teste de barreira sem submissão ao fluxo normal |
| F33 | Não há ramo de aprovação tipo 6 no código recuperado | REPROVADO | Pedido vazio: teste de barreira sem submissão ao fluxo normal |
| FX02 | Indicador CNPJ inválido | REPROVADO | Perfil fixo inexistente: PJ {"valid":0,"status":"ATIVA","mat":"1","natureAllowed":true} |
| FX04 | PJ filial | REPROVADO | Perfil fixo inexistente: PJ {"valid":1,"status":"ATIVA","mat":"2","natureAllowed":true} |
| FX12 | Flag de CPF nula e sem resultado explícito de null | REPROVADO | Perfil fixo inexistente: PF {"valid":null} |
| FX13 | Natureza jurídica nula | REPROVADO | Perfil fixo inexistente: PJ {"valid":1,"status":"ATIVA","mat":"1","nature":null} |

## T03.01 — Inclusão — ensaio isolado

| Caso | Objetivo | Resultado esperado por passo | Condição |
|---|---|---|---|
| I11 | CNPJ inválido e demais condições favoráveis | REPROVADO | Perfil fixo inexistente: PJ {"valid":0,"status":"ATIVA","mat":"1","natureAllowed":true} |
| I13 | PJ filial | REPROVADO | Perfil fixo inexistente: PJ {"valid":1,"status":"ATIVA","mat":"2","natureAllowed":true} |
| B05 | CPF com indicador nulo | REPROVADO | Perfil fixo inexistente: PF {"valid":null} |
| B06 | CPF não cadastrado; join vazio | REPROVADO | Perfil fixo inexistente: PF {"valid":1,"ausente":true} |
| B08 | CNPJ com validade 0 | REPROVADO | Perfil fixo inexistente: PJ {"valid":0,"status":"ATIVA","mat":"1","natureAllowed":true} |
| B11 | PJ filial | REPROVADO | Perfil fixo inexistente: PJ {"valid":1,"status":"ATIVA","mat":"2","natureAllowed":true} |
| B13 | Natureza jurídica nula | REPROVADO | Perfil fixo inexistente: PJ {"valid":1,"status":"ATIVA","mat":"1","nature":null} |
| B19 | PF duplicada no QSA | REPROVADO | QSA duplicado: ensaio isolado de deduplicação sem violar chave física |
| I18 | PJ duplicada em uma única solicitação | REPROVADO | Documento duplicado no mesmo pedido: ensaio de entrada isolado |
| B35 | Mesmo documento repetido em um lote | REPROVADO | Documento duplicado no mesmo pedido: ensaio de entrada isolado |

## T04.01 — Exclusão — ensaio isolado

| Caso | Objetivo | Resultado esperado por passo | Condição |
|---|---|---|---|
| B29 | Operação encerrada não representa responsabilidade ativa | APROVADO | Condição de responsabilidade não representada pelos contratos fixos; testar transformação isoladamente; Perfil fixo inexistente: PJ {"status":"BAIXADA","respEspecial":"ULTIMA_VERSAO_D"} |
| B30 | Última versão de contrato excluída | REPROVADO | Condição de responsabilidade não representada pelos contratos fixos; testar transformação isoladamente; Perfil fixo inexistente: PJ {"status":"BAIXADA","respEspecial":"INDEFINIDO"} |
| B36 | Contrato vence no instante de execução | REPROVADO | Condição de responsabilidade não representada pelos contratos fixos; testar transformação isoladamente; Perfil fixo inexistente: PJ {"status":"BAIXADA","respEspecial":"VENCIMENTO_A_CONFIRMAR"} |
| E29 | CNPJ ATIVA+contrato, porém troca via inclusão na mesma solicitação | APROVADO | Troca no mesmo pedido: confirmar semântica multi-ação e destino antes de execução isolada |
| EX05 | PJ ativa e responsável com Inclusão no mesmo pedido | APROVADO | Troca no mesmo pedido: confirmar semântica multi-ação e destino antes de execução isolada |
| B32 | Exclusão + Inclusão do mesmo componente | APROVADO | Troca no mesmo pedido: confirmar semântica multi-ação e destino antes de execução isolada |

## T05.01 — Unificação — ensaio isolado

| Caso | Objetivo | Resultado esperado por passo | Condição |
|---|---|---|---|
| U17 | QSA com repetição e total 150% | REPROVADO | QSA duplicado: ensaio isolado de deduplicação sem violar chave física |
| UX01 | CNPJ inválido na unificação | REPROVADO | Perfil fixo inexistente: PJ {"valid":0,"status":"ATIVA","mat":"1","natureAllowed":true} |
| UX03 | CNPJ filial em unificação | REPROVADO | Perfil fixo inexistente: PJ {"valid":1,"status":"ATIVA","mat":"2","natureAllowed":true} |

## T06.01 — Sequências — ensaio isolado

| Caso | Objetivo | Resultado esperado por passo | Condição |
|---|---|---|---|
| C01 | Formalização → Formalização | APROVADO → REPROVADO | Reuso entre pedidos inerente ao cenário: executar simulação isolada sem novos pedidos |
| C03 | Formalização → Exclusão | APROVADO → APROVADO | Reuso entre pedidos inerente ao cenário: executar simulação isolada sem novos pedidos; O mesmo papel exige alterações incompatíveis nos dados fixos entre passos |
| C05 | Inclusão → Formalização | APROVADO → REPROVADO | Reuso entre pedidos inerente ao cenário: executar simulação isolada sem novos pedidos |
| C06 | Inclusão → Inclusão | APROVADO → REPROVADO | Reuso entre pedidos inerente ao cenário: executar simulação isolada sem novos pedidos |
| C07 | Inclusão → Exclusão | APROVADO → APROVADO | Reuso entre pedidos inerente ao cenário: executar simulação isolada sem novos pedidos; O mesmo papel exige alterações incompatíveis nos dados fixos entre passos |
| C10 | Exclusão → Inclusão | APROVADO → REPROVADO | Reuso entre pedidos inerente ao cenário: executar simulação isolada sem novos pedidos |
| C11 | Exclusão → Exclusão | APROVADO → REPROVADO | Reuso entre pedidos inerente ao cenário: executar simulação isolada sem novos pedidos |
| C13 | Unificação → Formalização | APROVADO → REPROVADO | Reuso entre pedidos inerente ao cenário: executar simulação isolada sem novos pedidos |
| C15 | Unificação → Exclusão | APROVADO → APROVADO | Reuso entre pedidos inerente ao cenário: executar simulação isolada sem novos pedidos; O mesmo papel exige alterações incompatíveis nos dados fixos entre passos |
| C16 | Unificação → Unificação | APROVADO → REPROVADO | Reuso entre pedidos inerente ao cenário: executar simulação isolada sem novos pedidos |

## T07.01 — Integração — ensaio isolado

| Caso | Objetivo | Resultado esperado por passo | Condição |
|---|---|---|---|
| P03 | Reprovar uma PF e propagar rejeição da Formalização | REPROVADO | Divergência entre descrição e componente alvo; confirmar oráculo de propagação; Perfil fixo inexistente: PJ {"valid":0,"status":"ATIVA","mat":"1","natureAllowed":true} |
| P04 | Múltiplas ações no mesmo documento sem colisão | APROVADO → REPROVADO | Reuso entre pedidos inerente ao cenário: executar simulação isolada sem novos pedidos |
| P05 | Mesmo documento em solicitações diferentes | APROVADO → REPROVADO | Reuso entre pedidos inerente ao cenário: executar simulação isolada sem novos pedidos |
| P07 | Solicitação sem destino no MERGE | APROVADO | Injeção de falha técnica exige estrutura isolada e autorização |
| P14 | Executar duas solicitações concorrentes | APROVADO → REPROVADO | Reuso entre pedidos inerente ao cenário: executar simulação isolada sem novos pedidos |
| P15 | Falha após MERGE e antes dos eventos | APROVADO | Injeção de falha técnica exige estrutura isolada e autorização |
| P16 | Evento sem correspondente ativo | APROVADO | Injeção de falha técnica exige estrutura isolada e autorização |
