# Exclusão

35 cenários / 35 etapas. Planejamento funcional; não homologado. Papéis são variáveis locais de cada cenário, não identidades de cadastro.

## E01 — Exclusão

Categoria: Principal. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Exclusão

- Objetivo: Normal com 3 PJ, remove 1 PJ.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1, PJ_1; secundário não especificado; condições adicionais GE_1 PJ_1 VINCULO_PRESENTE.
- Ações no mesmo pedido: PJ_1 exclusão.
- Resultado esperado: APROVADO. Regra: exclusao_pj_parcial. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## E02 — Exclusão

Categoria: Principal. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Exclusão

- Objetivo: Normal com 3 PJ, remove 2; resta 1 PJ.
- Solicitação: 0 PF e 2 PJ (PJ_1, PJ_2); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA; PJ_2: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false); PJ_2: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário PJ_1, PJ_3, PF_1, PJ_2; secundário não especificado; condições adicionais GE_1 PJ_2 VINCULO_PRESENTE.
- Ações no mesmo pedido: PJ_1 exclusão; PJ_2 exclusão.
- Resultado esperado: APROVADO. Regra: conversao_normal_isolado. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## E03 — Exclusão

Categoria: Principal. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Exclusão

- Objetivo: Normal com 3 PJ, remove todas.
- Solicitação: 0 PF e 3 PJ (PJ_1, PJ_2, PJ_3); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA; PJ_2: rsit_docto_recta = BAIXADA; PJ_3: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false); PJ_2: SEM_REGISTRO (flag false); PJ_3: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário PJ_1, PJ_2, PF_1, PJ_3; secundário não especificado; condições adicionais GE_1 PJ_3 VINCULO_PRESENTE.
- Ações no mesmo pedido: PJ_1 exclusão; PJ_2 exclusão; PJ_3 exclusão.
- Resultado esperado: APROVADO. Regra: cancelamento_ge_sem_pj. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## E04 — Exclusão

Categoria: Principal. Papéis: PJ_1, PJ_2, PF_1.

### Passo 1 — Exclusão

- Objetivo: Normal com 2 PJ, remove uma.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário PJ_1, PJ_2, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: PJ_1 exclusão.
- Resultado esperado: APROVADO. Regra: conversao_normal_isolado. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## E05 — Exclusão

Categoria: Principal. Papéis: PJ_1, PJ_2, PF_1.

### Passo 1 — Exclusão

- Objetivo: Normal com 2 PJ, remove as duas.
- Solicitação: 0 PF e 2 PJ (PJ_1, PJ_2); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA; PJ_2: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false); PJ_2: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário PJ_1, PJ_2, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: PJ_1 exclusão; PJ_2 exclusão.
- Resultado esperado: APROVADO. Regra: cancelamento_ge_sem_pj. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## E06 — Exclusão

Categoria: Principal. Papéis: PJ_1, PF_1, PJ_2.

### Passo 1 — Exclusão

- Objetivo: Normal anômalo com 1 PJ, remove última.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário PJ_1, PF_1; secundário não especificado; condições adicionais GE_1 PJ_2 VINCULO_AUSENTE.
- Ações no mesmo pedido: PJ_1 exclusão.
- Resultado esperado: APROVADO. Regra: cancelamento_ge_sem_pj. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## E07 — Exclusão

Categoria: Principal. Papéis: PJ_1, PF_1.

### Passo 1 — Exclusão

- Objetivo: Isolado com 1 PJ, remove última.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 5; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário PJ_1, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: PJ_1 exclusão.
- Resultado esperado: APROVADO. Regra: cancelamento_ge_sem_pj. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## E08 — Exclusão

Categoria: Principal. Papéis: PJ_1, PJ_2, PF_1.

### Passo 1 — Exclusão

- Objetivo: Isolado anômalo com 2 PJs, remove uma.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 5; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário PJ_2, PF_1, PJ_1; secundário não especificado; condições adicionais GE_1 PJ_1 VINCULO_PRESENTE.
- Ações no mesmo pedido: PJ_1 exclusão.
- Resultado esperado: APROVADO. Regra: exclusao_isolado_anomalo. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## E09 — Exclusão

Categoria: Principal. Papéis: PJ_1, PJ_2, PF_1.

### Passo 1 — Exclusão

- Objetivo: Isolado anômalo com 2 PJ, remove ambas.
- Solicitação: 0 PF e 2 PJ (PJ_1, PJ_2); tipo GE código 5; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA; PJ_2: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false); PJ_2: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário PJ_1, PF_1, PJ_2; secundário não especificado; condições adicionais GE_1 PJ_2 VINCULO_PRESENTE.
- Ações no mesmo pedido: PJ_1 exclusão; PJ_2 exclusão.
- Resultado esperado: APROVADO. Regra: cancelamento_ge_sem_pj. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## E10 — Exclusão

Categoria: Principal. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Exclusão

- Objetivo: Gerencial com 3 PJ, remove uma.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 6; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1, PJ_1; secundário não especificado; condições adicionais GE_1 PJ_1 VINCULO_PRESENTE.
- Ações no mesmo pedido: PJ_1 exclusão.
- Resultado esperado: APROVADO. Regra: exclusao_gerencial. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## E11 — Exclusão

Categoria: Principal. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Exclusão

- Objetivo: Gerencial com 3 PJ, remove duas.
- Solicitação: 0 PF e 2 PJ (PJ_1, PJ_2); tipo GE código 6; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA; PJ_2: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false); PJ_2: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário PJ_1, PJ_3, PF_1, PJ_2; secundário não especificado; condições adicionais GE_1 PJ_2 VINCULO_PRESENTE.
- Ações no mesmo pedido: PJ_1 exclusão; PJ_2 exclusão.
- Resultado esperado: APROVADO. Regra: exclusao_gerencial. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## E12 — Exclusão

Categoria: Principal. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Exclusão

- Objetivo: Gerencial com 3 PJ, remove todas.
- Solicitação: 0 PF e 3 PJ (PJ_1, PJ_2, PJ_3); tipo GE código 6; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA; PJ_2: rsit_docto_recta = BAIXADA; PJ_3: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false); PJ_2: SEM_REGISTRO (flag false); PJ_3: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário PJ_1, PJ_2, PF_1, PJ_3; secundário não especificado; condições adicionais GE_1 PJ_3 VINCULO_PRESENTE.
- Ações no mesmo pedido: PJ_1 exclusão; PJ_2 exclusão; PJ_3 exclusão.
- Resultado esperado: APROVADO. Regra: cancelamento_ge_sem_pj. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## E13 — Exclusão

Categoria: Principal. Papéis: PJ_1, PJ_2, PF_1.

### Passo 1 — Exclusão

- Objetivo: Gerencial com 2 PJ, remove uma.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 6; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário PJ_1, PJ_2, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: PJ_1 exclusão.
- Resultado esperado: APROVADO. Regra: exclusao_gerencial. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## E14 — Exclusão

Categoria: Principal. Papéis: PJ_1, PJ_2, PF_1.

### Passo 1 — Exclusão

- Objetivo: Gerencial com 2 PJ, remove ambas.
- Solicitação: 0 PF e 2 PJ (PJ_1, PJ_2); tipo GE código 6; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA; PJ_2: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false); PJ_2: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário PJ_1, PJ_2, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: PJ_1 exclusão; PJ_2 exclusão.
- Resultado esperado: APROVADO. Regra: cancelamento_ge_sem_pj. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## E15 — Exclusão

Categoria: Principal. Papéis: PF_1, PJ_1, PJ_2.

### Passo 1 — Exclusão

- Objetivo: Excluir PF de grupo Normal | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 1 PF e 0 PJ (PF_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_1, PJ_2, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: exclusao_pf. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## E16 — Exclusão

Categoria: Principal. Papéis: PF_1, PJ_1, PJ_2.

### Passo 1 — Exclusão

- Objetivo: Excluir última PF de Normal | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 1 PF e 0 PJ (PF_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_1, PJ_2, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: composicao_ge_sem_pf. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## E17 — Exclusão

Categoria: Principal. Papéis: PF_1, PJ_1.

### Passo 1 — Exclusão

- Objetivo: Excluir PF de Isolado | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 1 PF e 0 PJ (PF_1); tipo GE código 5; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_1, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: exclusao_pf_isolado. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## E18 — Exclusão

Categoria: Principal. Papéis: PF_1, PJ_1, PJ_2.

### Passo 1 — Exclusão

- Objetivo: Excluir PF de Gerencial | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 1 PF e 0 PJ (PF_1); tipo GE código 6; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_1, PJ_2, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: exclusao_pf_gerencial. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## E19 — Exclusão

Categoria: Principal. Papéis: PJ_1, PF_1, PJ_2.

### Passo 1 — Exclusão

- Objetivo: Excluir PJ + PF simultaneamente.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário PJ_1, PJ_2, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: PJ_1 exclusão.
- Resultado esperado: APROVADO. Regra: exclusao_mista. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## E20 — Exclusão

Categoria: Principal. Papéis: PJ_1, PF_1.

### Passo 1 — Exclusão

- Objetivo: Excluir grupo todo PJ+PF.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 5; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário PJ_1, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: PJ_1 exclusão.
- Resultado esperado: APROVADO. Regra: cancelamento_ge_sem_pj. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## E21 — Exclusão

Categoria: Principal. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Exclusão

- Objetivo: Componente livre não pertence ao GE.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: PJ_1 exclusão.
- Resultado esperado: REPROVADO. Regra: componente_inexistente_no_ge. Fundamento: CRITERIO_FUNCIONAL_PROPOSTO.
- Execução: preparar condições iniciais; status NOT_RUN.

## E22 — Exclusão

Categoria: Principal. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Exclusão

- Objetivo: PJ pertence ao GE_2.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: PJ_1 exclusão.
- Resultado esperado: REPROVADO. Regra: componente_de_outro_ge. Fundamento: CRITERIO_FUNCIONAL_PROPOSTO.
- Execução: preparar condições iniciais; status NOT_RUN.

## E23 — Exclusão

Categoria: Principal. Papéis: PJ_1, PJ_2, PF_1.

### Passo 1 — Exclusão

- Objetivo: Excluir ambas as PJs do Normal.
- Solicitação: 0 PF e 2 PJ (PJ_1, PJ_2); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA; PJ_2: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false); PJ_2: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário PJ_1, PJ_2, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: PJ_1 exclusão; PJ_2 exclusão.
- Resultado esperado: APROVADO. Regra: cancelamento_ge_sem_pj. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## E24 — Exclusão

Categoria: Principal. Papéis: PF_1, PF_2, PJ_1, PJ_2.

### Passo 1 — Exclusão

- Objetivo: Excluir duas PFs em snapshot com 2 PFs | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 2 PF e 0 PJ (PF_1, PF_2); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_1, PJ_2, PF_1, PF_2; secundário não especificado; condições adicionais GE_1 PF_2 VINCULO_PRESENTE.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: exclusao_multiplas_pf. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## E25 — Exclusão

Categoria: Principal. Papéis: PJ_1, PJ_2, PF_1.

### Passo 1 — Exclusão

- Objetivo: CNPJ ATIVA sem ação 2 e sem responsabilidade.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = ATIVA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário PJ_1, PJ_2, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: PJ_1 exclusão.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_baixado. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## E26 — Exclusão

Categoria: Principal. Papéis: PJ_1, PJ_2, PF_1.

### Passo 1 — Exclusão

- Objetivo: CNPJ BAIXADA sem responsabilidade.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário PJ_1, PJ_2, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: PJ_1 exclusão.
- Resultado esperado: APROVADO. Regra: valida_cnpj_baixado. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## E27 — Exclusão

Categoria: Principal. Papéis: PJ_1, PJ_2, PF_1.

### Passo 1 — Exclusão

- Objetivo: CNPJ BAIXADA mas com contrato aberto.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: EXIGIR_ATIVA (flag true).
- Vínculos iniciais: primário PJ_1, PJ_2, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: PJ_1 exclusão.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_responsabilidade. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## E28 — Exclusão

Categoria: Principal. Papéis: PJ_1, PJ_2, PF_1.

### Passo 1 — Exclusão

- Objetivo: CNPJ INAPTA e sem responsabilidade.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = INAPTA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário PJ_2, PJ_1, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: PJ_1 exclusão.
- Resultado esperado: APROVADO. Regra: valida_cnpj_responsabilidade. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## E29 — Exclusão

Categoria: Principal. Papéis: PJ_1, PJ_2, PF_1.

### Passo 1 — Exclusão

- Objetivo: CNPJ ATIVA+contrato, porém troca via inclusão na mesma solicitação | Obrigatório: ação 2 do mesmo documento na mesma solicitação. GE destino não definido no catálogo..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = ATIVA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: EXIGIR_ATIVA (flag true).
- Vínculos iniciais: primário PJ_1, PJ_2, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: PJ_1 inclusão.
- Resultado esperado: APROVADO. Regra: flag_troca_componente. Fundamento: CRITERIO_FUNCIONAL_PROPOSTO.
- Execução: preparar condições iniciais; status NOT_RUN.
- Pendência: Confirmar regra de troca e GE destino da Inclusão no mesmo pedido.

## E30 — Exclusão

Categoria: Principal. Papéis: PJ_1, PJ_2, PF_1.

### Passo 1 — Exclusão

- Objetivo: PJ_1 recusada por contrato; PJ_2 elegível.
- Solicitação: 0 PF e 2 PJ (PJ_1, PJ_2); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA; PJ_2: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: EXIGIR_ATIVA (flag true); PJ_2: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário PJ_1, PJ_2, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: PJ_1 exclusão; PJ_2 exclusão.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_responsabilidade. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## EX01 — Exclusão

Categoria: Variante. Papéis: PJ_1, PJ_2, PF_1.

### Passo 1 — Exclusão

- Objetivo: PJ BAIXADA e sem responsabilidade.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário PJ_1, PJ_2, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_cnpj_baixado. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## EX02 — Exclusão

Categoria: Variante. Papéis: PJ_1, PJ_2, PF_1.

### Passo 1 — Exclusão

- Objetivo: PJ INAPTA e sem responsabilidade.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = INAPTA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário PJ_2, PJ_1, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_cnpj_baixado. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## EX03 — Exclusão

Categoria: Variante. Papéis: PJ_1, PJ_2, PF_1.

### Passo 1 — Exclusão

- Objetivo: PJ ATIVA sem ação 2.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = ATIVA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário PJ_1, PJ_2, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: PJ_1 exclusão.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_baixado. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## EX04 — Exclusão

Categoria: Variante. Papéis: PJ_1, PJ_2, PF_1.

### Passo 1 — Exclusão

- Objetivo: PJ BAIXADA com operação aberta.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: EXIGIR_ATIVA (flag true).
- Vínculos iniciais: primário PJ_1, PJ_2, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_responsabilidade. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## EX05 — Exclusão

Categoria: Variante. Papéis: PJ_1, PJ_2, PF_1.

### Passo 1 — Exclusão

- Objetivo: PJ ativa e responsável com Inclusão no mesmo pedido | Obrigatório: ação 2 do mesmo documento na mesma solicitação. GE destino não definido no catálogo..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = ATIVA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: EXIGIR_ATIVA (flag true).
- Vínculos iniciais: primário PJ_1, PJ_2, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: PJ_1 inclusão.
- Resultado esperado: APROVADO. Regra: flag_troca_componente. Fundamento: CRITERIO_FUNCIONAL_PROPOSTO.
- Execução: preparar condições iniciais; status NOT_RUN.
- Pendência: Confirmar regra de troca e GE destino da Inclusão no mesmo pedido.

