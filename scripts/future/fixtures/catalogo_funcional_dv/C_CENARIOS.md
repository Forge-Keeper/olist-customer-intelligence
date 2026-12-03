# Sequências

16 cenários / 32 etapas. Planejamento funcional; não homologado. Papéis são variáveis locais de cada cenário, não identidades de cadastro.

## C01 — Formalização → Formalização

Categoria: Sequência. Papéis: PJ_1, PF_1.

### Passo 1 — Formalização

- Objetivo: Formalizar novamente os mesmos componentes | Preparar estado inicial autorizado..
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_1 → PF_1 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_composicao_formalizacao. Fundamento: HIPOTESE_SEQUENCIA_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

### Passo 2 — Formalização

- Objetivo: Formalizar novamente os mesmos componentes | Preservar estado efetivo após o passo 1..
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_1 → PF_1 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: HIPOTESE_SEQUENCIA_A_HOMOLOGAR.
- Execução: preservar estado do passo anterior; status NOT_RUN.
- Atenção: Preservar estado real do passo anterior; não restaurar baseline.

## C02 — Formalização → Inclusão

Categoria: Sequência. Papéis: PJ_1, PF_1, PJ_2.

### Passo 1 — Formalização

- Objetivo: Incluir PJ_2 no GE recém-formalizado | Preparar estado inicial autorizado..
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_1 → PF_1 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_composicao_formalizacao. Fundamento: HIPOTESE_SEQUENCIA_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

### Passo 2 — Inclusão

- Objetivo: Incluir PJ_2 no GE recém-formalizado | Preservar estado efetivo após o passo 1. | Manter dados-base, salvo estado do passo anterior. | Resolver GE gerado no passo 1 após executar o passo anterior..
- Solicitação: 0 PF e 1 PJ (PJ_2); tipo GE código 5; alvo GE gerado no passo 1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_cnpj_em_outro_grupo. Fundamento: HIPOTESE_SEQUENCIA_A_HOMOLOGAR.
- Execução: preservar estado do passo anterior; status NOT_RUN.
- Atenção: Preservar estado real do passo anterior; não restaurar baseline.

## C03 — Formalização → Exclusão

Categoria: Sequência. Papéis: PJ_1, PF_1.

### Passo 1 — Formalização

- Objetivo: Excluir PJ_1 do GE recém-formalizado | Preparar estado inicial autorizado..
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_1 → PF_1 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_composicao_formalizacao. Fundamento: HIPOTESE_SEQUENCIA_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

### Passo 2 — Exclusão

- Objetivo: Excluir PJ_1 do GE recém-formalizado | Preservar estado efetivo após o passo 1. | Resolver GE gerado no passo 1 após executar o passo anterior..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 5; alvo GE gerado no passo 1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_cnpj_baixado. Fundamento: HIPOTESE_SEQUENCIA_A_HOMOLOGAR.
- Execução: preservar estado do passo anterior; status NOT_RUN.
- Atenção: Preservar estado real do passo anterior; não restaurar baseline.

## C04 — Formalização → Unificação

Categoria: Sequência. Papéis: PJ_1, PF_1, PJ_2, PF_2, PJ_3, PF_3, PJ_4.

### Passo 1 — Formalização

- Objetivo: Unificar com GE recém-formalizado como primário | Preparar estado inicial autorizado..
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_1 → PF_1 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_composicao_formalizacao. Fundamento: HIPOTESE_SEQUENCIA_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

### Passo 2 — Unificação

- Objetivo: Unificar com GE recém-formalizado como primário | Preservar estado efetivo após o passo 1. | Resolver GE gerado no passo 1 após executar o passo anterior..
- Solicitação: 1 PF e 1 PJ (PJ_2, PF_2); tipo GE código 5; alvo GE gerado no passo 1; secundários GE_1.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_3 → PF_3 50.00%, PF_2 50.00%; PJ_4 → PF_3 50.00%, PF_2 50.00%; PJ_2 → PF_3 50.00%, PF_2 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_unificacao. Fundamento: HIPOTESE_SEQUENCIA_A_HOMOLOGAR.
- Execução: preservar estado do passo anterior; status NOT_RUN.
- Atenção: Preservar estado real do passo anterior; não restaurar baseline.

## C05 — Inclusão → Formalização

Categoria: Sequência. Papéis: PJ_1, PJ_2, PJ_3, PF_1, PF_2, PJ_4, PF_3.

### Passo 1 — Inclusão

- Objetivo: Formalizar PJ_1 após sua inclusão | Preparar estado inicial autorizado. | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_cnpj_em_outro_grupo. Fundamento: HIPOTESE_SEQUENCIA_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

### Passo 2 — Formalização

- Objetivo: Formalizar PJ_1 após sua inclusão | Preservar estado efetivo após o passo 1. | QSA do passo aponta PJ_4, diferente da PJ solicitada; conferir se é intencional..
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_2); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_4 → PF_3 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: HIPOTESE_SEQUENCIA_A_HOMOLOGAR.
- Execução: preservar estado do passo anterior; status NOT_RUN.
- Pendência: Passo 2 solicita PJ_1, mas overlay aponta PJ_4. Confirmar se intencional.
- Atenção: Preservar estado real do passo anterior; não restaurar baseline.

## C06 — Inclusão → Inclusão

Categoria: Sequência. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: Repetir inclusão de PJ_1 | Preparar estado inicial autorizado. | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_cnpj_em_outro_grupo. Fundamento: HIPOTESE_SEQUENCIA_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

### Passo 2 — Inclusão

- Objetivo: Repetir inclusão de PJ_1 | Preservar estado efetivo após o passo 1. | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_em_outro_grupo. Fundamento: HIPOTESE_SEQUENCIA_A_HOMOLOGAR.
- Execução: preservar estado do passo anterior; status NOT_RUN.
- Atenção: Preservar estado real do passo anterior; não restaurar baseline.

## C07 — Inclusão → Exclusão

Categoria: Sequência. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: Excluir PJ_1 recém-incluída | Preparar estado inicial autorizado. | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_cnpj_em_outro_grupo. Fundamento: HIPOTESE_SEQUENCIA_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

### Passo 2 — Exclusão

- Objetivo: Excluir PJ_1 recém-incluída | Preservar estado efetivo após o passo 1..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_cnpj_baixado. Fundamento: HIPOTESE_SEQUENCIA_A_HOMOLOGAR.
- Execução: preservar estado do passo anterior; status NOT_RUN.
- Atenção: Preservar estado real do passo anterior; não restaurar baseline.

## C08 — Inclusão → Unificação

Categoria: Sequência. Papéis: PJ_1, PJ_2, PJ_3, PF_1, PJ_4, PF_2.

### Passo 1 — Inclusão

- Objetivo: Unificar após inclusão de PJ_1 | Preparar estado inicial autorizado. | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_cnpj_em_outro_grupo. Fundamento: HIPOTESE_SEQUENCIA_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

### Passo 2 — Unificação

- Objetivo: Unificar após inclusão de PJ_1 | Preservar estado efetivo após o passo 1..
- Solicitação: 1 PF e 1 PJ (PJ_4, PF_2); tipo GE código 1; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_2 → PF_1 50.00%, PF_2 50.00%; PJ_3 → PF_1 50.00%, PF_2 50.00%; PJ_4 → PF_1 50.00%, PF_2 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_unificacao. Fundamento: HIPOTESE_SEQUENCIA_A_HOMOLOGAR.
- Execução: preservar estado do passo anterior; status NOT_RUN.
- Atenção: Preservar estado real do passo anterior; não restaurar baseline.

## C09 — Exclusão → Formalização

Categoria: Sequência. Papéis: PJ_1, PJ_2, PF_1, PJ_3, PF_2.

### Passo 1 — Exclusão

- Objetivo: Formalizar após exclusão | Preparar estado inicial autorizado..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário PJ_1, PJ_2, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_cnpj_baixado. Fundamento: HIPOTESE_SEQUENCIA_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

### Passo 2 — Formalização

- Objetivo: Formalizar após exclusão | Preservar estado efetivo após o passo 1..
- Solicitação: 1 PF e 1 PJ (PJ_3, PF_2); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_3 → PF_2 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_composicao_formalizacao. Fundamento: HIPOTESE_SEQUENCIA_A_HOMOLOGAR.
- Execução: preservar estado do passo anterior; status NOT_RUN.
- Atenção: Preservar estado real do passo anterior; não restaurar baseline.

## C10 — Exclusão → Inclusão

Categoria: Sequência. Papéis: PJ_1, PJ_2, PF_1.

### Passo 1 — Exclusão

- Objetivo: Tentar incluir PJ_1 que permanece BAIXADA | Preparar estado inicial autorizado..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário PJ_1, PJ_2, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_cnpj_baixado. Fundamento: HIPOTESE_SEQUENCIA_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

### Passo 2 — Inclusão

- Objetivo: Tentar incluir PJ_1 que permanece BAIXADA | Preservar estado efetivo após o passo 1..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 5; alvo GE_2; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA; PJ_1: cindcd_cnpj_valid = 1.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_em_outro_grupo. Fundamento: HIPOTESE_SEQUENCIA_A_HOMOLOGAR.
- Execução: preservar estado do passo anterior; status NOT_RUN.
- Atenção: Preservar estado real do passo anterior; não restaurar baseline.

## C11 — Exclusão → Exclusão

Categoria: Sequência. Papéis: PJ_1, PJ_2, PF_1.

### Passo 1 — Exclusão

- Objetivo: Repetir exclusão de PJ_1 | Preparar estado inicial autorizado..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário PJ_1, PJ_2, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_cnpj_baixado. Fundamento: HIPOTESE_SEQUENCIA_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

### Passo 2 — Exclusão

- Objetivo: Repetir exclusão de PJ_1 | Preservar estado efetivo após o passo 1..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_baixado. Fundamento: HIPOTESE_SEQUENCIA_A_HOMOLOGAR.
- Execução: preservar estado do passo anterior; status NOT_RUN.
- Atenção: Preservar estado real do passo anterior; não restaurar baseline.

## C12 — Exclusão → Unificação

Categoria: Sequência. Papéis: PJ_1, PJ_2, PF_1, PJ_3, PF_2.

### Passo 1 — Exclusão

- Objetivo: Unificar após exclusão de PJ_1 | Preparar estado inicial autorizado..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário PJ_1, PJ_2, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_cnpj_baixado. Fundamento: HIPOTESE_SEQUENCIA_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

### Passo 2 — Unificação

- Objetivo: Unificar após exclusão de PJ_1 | Preservar estado efetivo após o passo 1..
- Solicitação: 1 PF e 1 PJ (PJ_3, PF_2); tipo GE código 1; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_1 → PF_1 50.00%, PF_2 50.00%; PJ_2 → PF_1 50.00%, PF_2 50.00%; PJ_3 → PF_1 50.00%, PF_2 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_unificacao. Fundamento: HIPOTESE_SEQUENCIA_A_HOMOLOGAR.
- Execução: preservar estado do passo anterior; status NOT_RUN.
- Atenção: Preservar estado real do passo anterior; não restaurar baseline.

## C13 — Unificação → Formalização

Categoria: Sequência. Papéis: PJ_1, PF_1, PJ_2, PJ_3, PF_2, PF_3, PJ_4, PF_4.

### Passo 1 — Unificação

- Objetivo: Formalizar PJ_1 após migração | Preparar estado inicial autorizado..
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 1; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_2 → PF_2 50.00%, PF_1 50.00%; PJ_3 → PF_2 50.00%, PF_1 50.00%; PJ_1 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_2; secundário PJ_1, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_composicao_unificacao. Fundamento: HIPOTESE_SEQUENCIA_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

### Passo 2 — Formalização

- Objetivo: Formalizar PJ_1 após migração | Preservar estado efetivo após o passo 1. | QSA do passo aponta PJ_4, diferente da PJ solicitada; conferir se é intencional..
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_3); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_4 → PF_4 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: HIPOTESE_SEQUENCIA_A_HOMOLOGAR.
- Execução: preservar estado do passo anterior; status NOT_RUN.
- Pendência: Passo 2 solicita PJ_1, mas overlay aponta PJ_4. Confirmar se intencional.
- Atenção: Preservar estado real do passo anterior; não restaurar baseline.

## C14 — Unificação → Inclusão

Categoria: Sequência. Papéis: PJ_1, PF_1, PJ_2, PJ_3, PF_2, PJ_4.

### Passo 1 — Unificação

- Objetivo: Incluir PJ_4 após unificação | Preparar estado inicial autorizado..
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 1; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_2 → PF_2 50.00%, PF_1 50.00%; PJ_3 → PF_2 50.00%, PF_1 50.00%; PJ_1 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_2; secundário PJ_1, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_composicao_unificacao. Fundamento: HIPOTESE_SEQUENCIA_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

### Passo 2 — Inclusão

- Objetivo: Incluir PJ_4 após unificação | Preservar estado efetivo após o passo 1. | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 0 PF e 1 PJ (PJ_4); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_cnpj_em_outro_grupo. Fundamento: HIPOTESE_SEQUENCIA_A_HOMOLOGAR.
- Execução: preservar estado do passo anterior; status NOT_RUN.
- Atenção: Preservar estado real do passo anterior; não restaurar baseline.

## C15 — Unificação → Exclusão

Categoria: Sequência. Papéis: PJ_1, PF_1, PJ_2, PJ_3, PF_2.

### Passo 1 — Unificação

- Objetivo: Excluir PJ_1 após migração | Preparar estado inicial autorizado..
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 1; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_2 → PF_2 50.00%, PF_1 50.00%; PJ_3 → PF_2 50.00%, PF_1 50.00%; PJ_1 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_2; secundário PJ_1, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_composicao_unificacao. Fundamento: HIPOTESE_SEQUENCIA_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

### Passo 2 — Exclusão

- Objetivo: Excluir PJ_1 após migração | Preservar estado efetivo após o passo 1..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_cnpj_baixado. Fundamento: HIPOTESE_SEQUENCIA_A_HOMOLOGAR.
- Execução: preservar estado do passo anterior; status NOT_RUN.
- Atenção: Preservar estado real do passo anterior; não restaurar baseline.

## C16 — Unificação → Unificação

Categoria: Sequência. Papéis: PJ_1, PF_1, PJ_2, PJ_3, PF_2.

### Passo 1 — Unificação

- Objetivo: Repetir unificação do secundário já processado | Preparar estado inicial autorizado..
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 1; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_2 → PF_2 50.00%, PF_1 50.00%; PJ_3 → PF_2 50.00%, PF_1 50.00%; PJ_1 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_2; secundário PJ_1, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_composicao_unificacao. Fundamento: HIPOTESE_SEQUENCIA_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

### Passo 2 — Unificação

- Objetivo: Repetir unificação do secundário já processado | Preservar estado efetivo após o passo 1..
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 1; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_2 → PF_2 50.00%, PF_1 50.00%; PJ_3 → PF_2 50.00%, PF_1 50.00%; PJ_1 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_unificacao. Fundamento: HIPOTESE_SEQUENCIA_A_HOMOLOGAR.
- Execução: preservar estado do passo anterior; status NOT_RUN.
- Atenção: Preservar estado real do passo anterior; não restaurar baseline.

