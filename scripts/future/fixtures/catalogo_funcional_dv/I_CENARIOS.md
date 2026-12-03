# Inclusão

20 cenários / 20 etapas. Planejamento funcional; não homologado. Papéis são variáveis locais de cada cenário, não identidades de cadastro.

## I01 — Inclusão

Categoria: Principal. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: PJ nova, QSA 100% com controladora PJ_3 | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_qsa. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## I02 — Inclusão

Categoria: Principal. Papéis: PF_1, PJ_1, PJ_2, PF_2.

### Passo 1 — Inclusão

- Objetivo: PF majoritária 50% na PJ_1.
- Solicitação: 1 PF e 0 PJ (PF_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_1 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_1, PJ_2, PF_2; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_socio_major. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## I03 — Inclusão

Categoria: Principal. Papéis: PJ_1, PJ_2, PF_1.

### Passo 1 — Inclusão

- Objetivo: PJ nova em Isolado; confirmar conversão 5→1 | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 5; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_qsa. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## I04 — Inclusão

Categoria: Principal. Papéis: PF_1, PJ_1, PF_2.

### Passo 1 — Inclusão

- Objetivo: PF majoritária 50% em Isolado; manter tipo 5?.
- Solicitação: 1 PF e 0 PJ (PF_1); tipo GE código 5; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_1 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_1, PF_2; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_socio_major. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## I05 — Inclusão

Categoria: Principal. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: PJ em Gerencial; regra permite PJ, eventos por tipo 6 pendentes | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 6; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_cnpj_natureza_jurid. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## I06 — Inclusão

Categoria: Principal. Papéis: PF_1, PJ_1, PJ_2, PF_2, PF_3, PF_4.

### Passo 1 — Inclusão

- Objetivo: PF em tipo 6 apesar de ser majoritária.
- Solicitação: 1 PF e 0 PJ (PF_1); tipo GE código 6; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_2 → PF_1 50.00%, PF_3 25.00%, PF_4 25.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_1, PJ_2, PF_2; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_socios_sao_pf. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## I07 — Inclusão

Categoria: Principal. Papéis: PJ_1, PJ_2, PF_1.

### Passo 1 — Inclusão

- Objetivo: PJ já pertence ao próprio GE | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_1, PJ_2, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_em_outro_grupo. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## I08 — Inclusão

Categoria: Principal. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: PJ pertence ao GE_2 | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_em_outro_grupo. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## I09 — Inclusão

Categoria: Principal. Papéis: PF_1, PJ_1, PJ_2, PF_2.

### Passo 1 — Inclusão

- Objetivo: PF pertence ao GE_2 e possui 60% da PJ_2 | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 1 PF e 0 PJ (PF_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_1, PJ_2, PF_2; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cpf_em_outro_grupo. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## I10 — Inclusão

Categoria: Principal. Papéis: PF_1, PJ_1, PJ_2, PF_2.

### Passo 1 — Inclusão

- Objetivo: CPF inválido; os demais atributos são válidos.
- Solicitação: 1 PF e 0 PJ (PF_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PF_1: cindcd_cpf_valid = 0.
- QSA: PJ_1 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_1, PJ_2, PF_2; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cpf_ativo_receita. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## I11 — Inclusão

Categoria: Principal. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: CNPJ inválido e demais condições favoráveis.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: cindcd_cnpj_valid = 0.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_ativo_receita. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## I12 — Inclusão

Categoria: Principal. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: PJ não ativa na Receita.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_ativo_receita. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## I13 — Inclusão

Categoria: Principal. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: PJ filial.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rmtriz_flial_cnpj = 2.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_matriz. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## I14 — Inclusão

Categoria: Principal. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: Natureza jurídica fora da lista permitida no shared_rules.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rnatur_jurid = Organização Religiosa.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_natureza_jurid. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## I15 — Inclusão

Categoria: Principal. Papéis: PJ_1, PJ_2, PJ_3, PF_1, PJ_4.

### Passo 1 — Inclusão

- Objetivo: QSA soma 90% apenas no caso.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_1 → PJ_4 90.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_qsa. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## I16 — Inclusão

Categoria: Principal. Papéis: PF_1, PJ_1, PF_2.

### Passo 1 — Inclusão

- Objetivo: PF participa com 40% na PJ_1.
- Solicitação: 1 PF e 0 PJ (PF_1); tipo GE código 5; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_1 → PF_2 60.00%, PF_1 40.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_1, PF_2; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_socio_major. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## I17 — Inclusão

Categoria: Principal. Papéis: PJ_1, PF_1, PJ_2, PJ_3, PF_2.

### Passo 1 — Inclusão

- Objetivo: Inclusão conjunta PJ+PF sem eventos duplicados.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_1 → PJ_3 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_2; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_socio_major. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## I18 — Inclusão

Categoria: Principal. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: PJ duplicada em uma única solicitação | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 0 PF e 2 PJ (PJ_1, PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: deduplicacao_solicitacao_inclusao. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## IX01 — Inclusão

Categoria: Variante. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: PJ natureza permitida e QSA 100.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rnatur_jurid = Sociedade Empresária Limitada.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_cnpj_natureza_jurid. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## IX02 — Inclusão

Categoria: Variante. Papéis: PF_1, PJ_1, PJ_2, PF_2.

### Passo 1 — Inclusão

- Objetivo: PF 50% em PJ_1; isolando participação.
- Solicitação: 1 PF e 0 PJ (PF_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_1 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_1, PJ_2, PF_2; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_socio_major. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

