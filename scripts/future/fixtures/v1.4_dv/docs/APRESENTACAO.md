# GRUP | Testes integrados DV

v1.4 RC1 • 30/11/2026 • Planejamento, não homologado

---
## 1. Por que a revisão?
- A restrição do Backend invalida a estratégia de reuso entre lotes.
- Restaurar a massa não libera CPF/CNPJ.
- Escopo agora exclusivamente DV.

---
## 2. Nova estratégia
- 100 PF + 100 PJ existentes, sem criar novos documentos.
- Identidades reservadas por solicitação e rodada.
- Um caso por lote até validar compatibilidade física.
- Disponibilidade verificada antes de enviar.

---
## 3. Cobertura
217 casos • 237 etapas • 7 rodadas

190 candidatas • 16 bloqueadas • 31 segregadas

---
## 4. Rodadas
| Rodada | Objetivo | Casos | Etapas | Candidatas | Bloqueadas | Segregadas | PF | PJ |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| R01 | Smoke test | 8 | 8 | 8 | 0 | 0 | 5 | 8 |
| R02 | Formalização | 63 | 64 | 58 | 3 | 3 | 89 | 89 |
| R03 | Inclusão | 41 | 41 | 38 | 1 | 2 | 16 | 24 |
| R04 | Exclusão | 40 | 40 | 35 | 5 | 0 | 8 | 46 |
| R05 | Unificação | 31 | 31 | 28 | 3 | 0 | 33 | 42 |
| R06 | Sequências | 16 | 32 | 12 | 0 | 20 | 7 | 12 |
| R07 | Integração | 18 | 21 | 11 | 4 | 6 | 5 | 17 |

---
## 5. R02 é a maior pressão
89 PF e 89 PJ reservados; 11 restantes de cada tipo, antes de considerar ocupações reais. Não há prova de disponibilidade real.

---
## 6. Execução
Conciliar → preparar → conferir → reservar → enviar → validar → registrar.

---
## 7. Decisões da equipe
Confirmar documentos livres, liberação entre rodadas, oráculos e preparador físico. Sem autorização de envio até o aceite. Nenhum resultado E2E confirmado.
