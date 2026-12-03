# Unificação

30 cenários / 30 etapas. Planejamento funcional; não homologado. Papéis são variáveis locais de cada cenário, não identidades de cadastro.

## U01 — Unificação

Categoria: Principal. Papéis: PJ_1, PF_1, PJ_2, PJ_3, PJ_4, PF_2, PJ_5.

### Passo 1 — Unificação

- Objetivo: Controle comum 50/50 em todas as PJs; conferir eventos e tipo final.
- Solicitação: 1 PF e 2 PJ (PJ_1, PF_1, PJ_2); tipo GE código 1; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_3 → PF_2 50.00%, PF_1 50.00%; PJ_4 → PF_2 50.00%, PF_1 50.00%; PJ_1 → PF_2 50.00%, PF_1 50.00%; PJ_2 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_3, PJ_4, PF_2; secundário PJ_1, PF_1, PJ_2; condições adicionais GE_2 PJ_2 VINCULO_PRESENTE; GE_2 PJ_5 VINCULO_AUSENTE.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_composicao_grupo_economico. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## U02 — Unificação

Categoria: Principal. Papéis: PJ_1, PF_1, PJ_2, PJ_3, PF_2.

### Passo 1 — Unificação

- Objetivo: Controle comum 50/50 em todas as PJs; conferir eventos e tipo final.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 1; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_2 → PF_2 50.00%, PF_1 50.00%; PJ_3 → PF_2 50.00%, PF_1 50.00%; PJ_1 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_2; secundário PJ_1, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_composicao_grupo_economico. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## U03 — Unificação

Categoria: Principal. Papéis: PJ_1, PJ_2, PF_1, PJ_3, PJ_4, PF_2.

### Passo 1 — Unificação

- Objetivo: Controle comum 50/50 em todas as PJs; conferir eventos e tipo final.
- Solicitação: 1 PF e 2 PJ (PJ_1, PJ_2, PF_1); tipo GE código 1; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_3 → PF_2 50.00%, PF_1 50.00%; PJ_4 → PF_2 50.00%, PF_1 50.00%; PJ_1 → PF_2 50.00%, PF_1 50.00%; PJ_2 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_3, PJ_4, PF_2; secundário PJ_1, PJ_2, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_composicao_grupo_economico. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## U04 — Unificação

Categoria: Principal. Papéis: PJ_1, PJ_2, PF_1, PJ_3, PF_2.

### Passo 1 — Unificação

- Objetivo: Primário Isolado não atende o requisito atual de >=2 PJ no próprio GE.
- Solicitação: 1 PF e 2 PJ (PJ_1, PJ_2, PF_1); tipo GE código 5; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_3 → PF_2 50.00%, PF_1 50.00%; PJ_1 → PF_2 50.00%, PF_1 50.00%; PJ_2 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_3, PF_2; secundário PJ_1, PJ_2, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_grupo_economico. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## U05 — Unificação

Categoria: Principal. Papéis: PJ_1, PF_1, PJ_2, PF_2.

### Passo 1 — Unificação

- Objetivo: Primário Isolado não atende o requisito atual de >=2 PJ no próprio GE.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 5; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_2 → PF_2 50.00%, PF_1 50.00%; PJ_1 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PF_2; secundário PJ_1, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_grupo_economico. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## U06 — Unificação

Categoria: Principal. Papéis: PJ_1, PJ_2, PF_1, PJ_3, PF_2.

### Passo 1 — Unificação

- Objetivo: Primário Isolado não atende o requisito atual de >=2 PJ no próprio GE.
- Solicitação: 1 PF e 2 PJ (PJ_1, PJ_2, PF_1); tipo GE código 5; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_3 → PF_2 50.00%, PF_1 50.00%; PJ_1 → PF_2 50.00%, PF_1 50.00%; PJ_2 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_3, PF_2; secundário PJ_1, PJ_2, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_grupo_economico. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## U07 — Unificação

Categoria: Principal. Papéis: PJ_1, PJ_2, PF_1, PJ_3, PJ_4, PF_2.

### Passo 1 — Unificação

- Objetivo: Controle comum 50/50 em todas as PJs; conferir eventos e tipo final.
- Solicitação: 1 PF e 2 PJ (PJ_1, PJ_2, PF_1); tipo GE código 6; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_3 → PF_2 50.00%, PF_1 50.00%; PJ_4 → PF_2 50.00%, PF_1 50.00%; PJ_1 → PF_2 50.00%, PF_1 50.00%; PJ_2 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_3, PJ_4, PF_2; secundário PJ_1, PJ_2, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_composicao_grupo_economico. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## U08 — Unificação

Categoria: Principal. Papéis: PJ_1, PF_1, PJ_2, PJ_3, PF_2.

### Passo 1 — Unificação

- Objetivo: Controle comum 50/50 em todas as PJs; conferir eventos e tipo final.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 6; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_2 → PF_2 50.00%, PF_1 50.00%; PJ_3 → PF_2 50.00%, PF_1 50.00%; PJ_1 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_2; secundário PJ_1, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_composicao_grupo_economico. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## U09 — Unificação

Categoria: Principal. Papéis: PJ_1, PJ_2, PF_1, PJ_3, PJ_4, PF_2.

### Passo 1 — Unificação

- Objetivo: Controle comum 50/50 em todas as PJs; conferir eventos e tipo final.
- Solicitação: 1 PF e 2 PJ (PJ_1, PJ_2, PF_1); tipo GE código 6; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_3 → PF_2 50.00%, PF_1 50.00%; PJ_4 → PF_2 50.00%, PF_1 50.00%; PJ_1 → PF_2 50.00%, PF_1 50.00%; PJ_2 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_3, PJ_4, PF_2; secundário PJ_1, PJ_2, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_composicao_grupo_economico. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## U10 — Unificação

Categoria: Principal. Papéis: PJ_1, PF_1, PJ_2, PJ_3, PF_2.

### Passo 1 — Unificação

- Objetivo: Apenas a PF primária controla todas as PJs.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 1; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_2 → PF_2 100.00%; PJ_3 → PF_2 100.00%; PJ_1 → PF_2 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_2; secundário PJ_1, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_unificacao. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## U11 — Unificação

Categoria: Principal. Papéis: PJ_1, PF_1, PJ_2, PJ_3, PF_2.

### Passo 1 — Unificação

- Objetivo: Duas PFs com 50% em todas as PJs.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 1; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_2 → PF_2 50.00%, PF_1 50.00%; PJ_3 → PF_2 50.00%, PF_1 50.00%; PJ_1 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_2; secundário PJ_1, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_composicao_unificacao. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## U12 — Unificação

Categoria: Principal. Papéis: PJ_1, PF_1, PJ_2, PJ_3, PF_2.

### Passo 1 — Unificação

- Objetivo: Sem PF com >=50% em todas as PJs.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 1; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_2 → PF_2 49.99%, PF_1 50.01%; PJ_3 → PF_2 50.01%, PF_1 49.99%; PJ_1 → PF_2 50.01%, PF_1 49.99%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_2; secundário PJ_1, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_unificacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## U13 — Unificação

Categoria: Principal. Papéis: PJ_1, PF_1, PJ_2, PJ_3, PF_2.

### Passo 1 — Unificação

- Objetivo: Sem controlador comum para todas as PJs.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 1; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_2 → PF_1 100.00%; PJ_3 → PF_2 100.00%; PJ_1 → PF_1 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_2; secundário PJ_1, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_unificacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## U14 — Unificação

Categoria: Principal. Papéis: PJ_1, PF_1, PJ_2, PJ_3, PF_2.

### Passo 1 — Unificação

- Objetivo: Dois controladores 50/50.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 1; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_2 → PF_2 50.00%, PF_1 50.00%; PJ_3 → PF_2 50.00%, PF_1 50.00%; PJ_1 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_2; secundário PJ_1, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_composicao_unificacao. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## U15 — Unificação

Categoria: Principal. Papéis: PJ_1, PF_1, PJ_2, PJ_3, PF_2.

### Passo 1 — Unificação

- Objetivo: QSA ausente de uma PJ.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 1; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_2 → ; PJ_3 → PF_2 50.00%, PF_1 50.00%; PJ_1 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_2; secundário PJ_1, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_qsa. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## U16 — Unificação

Categoria: Principal. Papéis: PJ_1, PF_1, PJ_2, PJ_3, PF_2.

### Passo 1 — Unificação

- Objetivo: QSA 99% de uma PJ.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 1; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_2 → PF_2 49.00%, PF_1 50.00%; PJ_3 → PF_2 50.00%, PF_1 50.00%; PJ_1 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_2; secundário PJ_1, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_qsa. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## U17 — Unificação

Categoria: Principal. Papéis: PJ_1, PF_1, PJ_2, PJ_3, PF_2.

### Passo 1 — Unificação

- Objetivo: QSA com repetição e total 150%.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 1; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_2 → PF_2 50.00%, PF_2 50.00%, PF_1 50.00%; PJ_3 → PF_2 50.00%, PF_1 50.00%; PJ_1 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_2; secundário PJ_1, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_qsa. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## U18 — Unificação

Categoria: Principal. Papéis: PJ_1, PF_1, PJ_2, PJ_3, PF_2.

### Passo 1 — Unificação

- Objetivo: PF secundária não elegível.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 1; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_2 → PF_2 100.00%; PJ_3 → PF_2 100.00%; PJ_1 → PF_2 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_2; secundário PJ_1, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_unificacao. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## U19 — Unificação

Categoria: Principal. Papéis: PJ_1, PF_1, PJ_2, PJ_3, PF_2.

### Passo 1 — Unificação

- Objetivo: Sobreposição PJ_2 entre primário e secundário no snapshot.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 1; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_2 → PF_2 50.00%, PF_1 50.00%; PJ_3 → PF_2 50.00%, PF_1 50.00%; PJ_1 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_2; secundário PJ_1, PF_1; condições adicionais GE_2 PJ_2 VINCULO_PRESENTE.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: left_anti_componentes_unificacao. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## U20 — Unificação

Categoria: Principal. Papéis: PJ_1, PF_1, PJ_2, PJ_3, PF_2, PJ_4, PJ_5, PF_3.

### Passo 1 — Unificação

- Objetivo: Unificação de três grupos com terceira PF potencialmente não elegível.
- Solicitação: 2 PF e 3 PJ (PJ_1, PF_1, PJ_2, PJ_3, PF_2); tipo GE código 1; alvo GE_1; secundários GE_2, GE_3.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_4 → PF_3 50.00%, PF_1 50.00%; PJ_5 → PF_3 50.00%, PF_1 50.00%; PJ_1 → PF_3 50.00%, PF_1 50.00%; PJ_2 → PF_3 50.00%, PF_1 50.00%; PJ_3 → PF_3 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_4, PJ_5, PF_3; secundário PJ_1, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_unificacao. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## U21 — Unificação

Categoria: Principal. Papéis: PJ_1, PF_1, PF_2.

### Passo 1 — Unificação

- Objetivo: Primário ausente; confirmar falha controlada | Código inexistente proposital; não criar GE para corrigir o caso..
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código a definir/não aplicável; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_1 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário PJ_1, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: flag_ge_primario. Fundamento: CRITERIO_FUNCIONAL_PROPOSTO.
- Execução: preparar condições iniciais; status NOT_RUN.

## UX01 — Unificação

Categoria: Variante. Papéis: PJ_1, PF_1, PJ_2, PJ_3, PF_2.

### Passo 1 — Unificação

- Objetivo: CNPJ inválido na unificação.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 1; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: cindcd_cnpj_valid = 0.
- QSA: PJ_2 → PF_2 50.00%, PF_1 50.00%; PJ_3 → PF_2 50.00%, PF_1 50.00%; PJ_1 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_2; secundário PJ_1, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_ativo_receita. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## UX02 — Unificação

Categoria: Variante. Papéis: PJ_1, PF_1, PJ_2, PJ_3, PF_2.

### Passo 1 — Unificação

- Objetivo: CNPJ INAPTA na unificação.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 1; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = INAPTA.
- QSA: PJ_2 → PF_2 50.00%, PF_1 50.00%; PJ_3 → PF_2 50.00%, PF_1 50.00%; PJ_1 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_2; secundário PJ_1, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_ativo_receita. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## UX03 — Unificação

Categoria: Variante. Papéis: PJ_1, PF_1, PJ_2, PJ_3, PF_2.

### Passo 1 — Unificação

- Objetivo: CNPJ filial em unificação.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 1; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rmtriz_flial_cnpj = 2.
- QSA: PJ_2 → PF_2 50.00%, PF_1 50.00%; PJ_3 → PF_2 50.00%, PF_1 50.00%; PJ_1 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_2; secundário PJ_1, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_matriz. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## UX04 — Unificação

Categoria: Variante. Papéis: PJ_1, PF_1, PJ_2, PJ_3, PF_2.

### Passo 1 — Unificação

- Objetivo: Soma de QSA 99 na unificação.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 1; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_2 → PF_2 49.00%, PF_1 50.00%; PJ_3 → PF_2 50.00%, PF_1 50.00%; PJ_1 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_2; secundário PJ_1, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_qsa. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## UX05 — Unificação

Categoria: Variante. Papéis: PJ_1, PF_1, PJ_2, PJ_3, PF_2.

### Passo 1 — Unificação

- Objetivo: CPF do primário inválido.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 1; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PF_2: cindcd_cpf_valid = 0.
- QSA: PJ_2 → PF_2 50.00%, PF_1 50.00%; PJ_3 → PF_2 50.00%, PF_1 50.00%; PJ_1 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_2; secundário PJ_1, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cpf_ativo_receita. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## UX06 — Unificação

Categoria: Variante. Papéis: PJ_1, PJ_2, PF_1, PJ_3, PF_2.

### Passo 1 — Unificação

- Objetivo: Inversão de grupo primário passa a Isolado com 1 PJ.
- Solicitação: 1 PF e 2 PJ (PJ_1, PJ_2, PF_1); tipo GE código 5; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_1 → PF_1 50.00%, PF_2 50.00%; PJ_2 → PF_1 50.00%, PF_2 50.00%; PJ_3 → PF_1 50.00%, PF_2 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_3, PF_2; secundário PJ_1, PJ_2, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: flag_ge_primario. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## UX07 — Unificação

Categoria: Variante. Papéis: PJ_1, PF_1, PJ_2, PJ_3, PF_2.

### Passo 1 — Unificação

- Objetivo: Controle comum 50/50 em todas as PJs.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 1; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_2 → PF_2 50.00%, PF_1 50.00%; PJ_3 → PF_2 50.00%, PF_1 50.00%; PJ_1 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_2; secundário PJ_1, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_composicao_unificacao. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## UX08 — Unificação

Categoria: Variante. Papéis: PJ_1, PF_1, PJ_2, PJ_3, PF_2.

### Passo 1 — Unificação

- Objetivo: PF primária 49,99 em uma PJ; nenhum controlador comum.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 1; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_2 → PF_2 49.99%, PF_1 50.01%; PJ_3 → PF_2 50.01%, PF_1 49.99%; PJ_1 → PF_2 50.01%, PF_1 49.99%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_2; secundário PJ_1, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_unificacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## UX09 — Unificação

Categoria: Variante. Papéis: PJ_1, PF_1, PJ_2, PJ_3, PF_2.

### Passo 1 — Unificação

- Objetivo: QSA nulo/ausente no enriquecimento.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 1; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_2 → ; PJ_3 → PF_2 50.00%, PF_1 50.00%; PJ_1 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_2; secundário PJ_1, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_unificacao. Fundamento: CRITERIO_FUNCIONAL_PROPOSTO.
- Execução: preparar condições iniciais; status NOT_RUN.

