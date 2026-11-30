# Roteiro de execução — DV

**Não iniciar a submissão pela v1.3 nem executar os JSONs de planejamento como tasks.**

| Rodada | Objetivo | Casos | Etapas | Candidatas | Bloqueadas | Segregadas | PF | PJ |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| R01 | Smoke test | 8 | 8 | 8 | 0 | 0 | 5 | 8 |
| R02 | Formalização | 63 | 64 | 58 | 3 | 3 | 89 | 89 |
| R03 | Inclusão | 41 | 41 | 38 | 1 | 2 | 16 | 24 |
| R04 | Exclusão | 40 | 40 | 35 | 5 | 0 | 8 | 46 |
| R05 | Unificação | 31 | 31 | 28 | 3 | 0 | 33 | 42 |
| R06 | Sequências | 16 | 32 | 12 | 0 | 20 | 7 | 12 |
| R07 | Integração | 18 | 21 | 11 | 4 | 6 | 5 | 17 |

## Antes de cada rodada
1. Confirmar catálogo, documentos livres e pedidos já criados; reservar somente os necessários. Registrar evidência da disponibilidade.
2. Confirmar aprovação do preparador físico, baseline, configuração DV e ambiente ocioso.
3. Gerar matriz resolvida localmente; validar unicidade documental em toda a rodada, inclusive lotes. Não enviar documento bloqueado, mesmo após recusa.
4. Preparar um cenário por lote; conferir atributos, QSA, responsabilidade e vínculos de acordo com o oráculo. Não alterar CPF/CNPJ.
5. Enviar solicitação e registrar correlação, horários e evidência. Aguardar conclusão do fluxo. Comparar decisão e estado final.
6. Em sequências: capturar resultado e código gerado antes de preparar o passo seguinte. Não restaurar estado intermediário.
7. Ao encerrar: reconciliar documentos consumidos, casos pendentes e incidentes. Só avançar com liberação de recursos confirmada.

## Responsabilidades propostas
| Equipe | Entrega |
|---|---|
| Dados/Motor | Preparação física, regra, decisão, eventos e persistência |
| Backend | Disponibilidade, restrição de unicidade, correlação e encerramento |
| Frontend | Submissão autorizada, barreiras de entrada e evidências de interface |
| QA/negócio | Oráculos, priorização, registro PASS/FAIL/BLOCKED e aceite |

## Job futuro
Sete tasks (R01 a R07), mesma implementação e parâmetro rodada. MOCK_SETUP separado quando necessário. Não existe job v1.4 executável homologado nesta entrega. Não usar a definição de job anterior com estes JSONs. O ambiente aceito será somente DV.

## Roteiro específico
- R01: validar os quatro fluxos básicos e uma negativa por ação antes da expansão.
- R02: composição e variantes de formalização; 89 PF/89 PJ reservados, maior pressão de capacidade.
- R03: elegibilidade cadastral, societária e vínculo existente.
- R04: exclusões, responsabilidade, alteração de composição e efeitos.
- R05: grupos primário/secundário, elegibilidade, composição e migração.
- R06: apenas sequências sem reuso de documento; manter efeitos entre passos.
- R07: integração e persistência; separar testes técnicos que exijam injeção ou reuso.
