# Formalização

62 cenários / 63 etapas. Planejamento funcional; não homologado. Papéis são variáveis locais de cada cenário, não identidades de cadastro.

## F01 — Formalização

Categoria: Principal. Papéis: nenhum.

### Passo 1 — Formalização

- Objetivo: Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor. | aCompoGrpEconm=[]; teste negativo de entrada vazia; pode ser barrado antes do Motor. | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 0 PF e 0 PJ (sem componentes); tipo GE código 1; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.
- Atenção: Pedido vazio: se a UI impedir envio, registrar cobertura de interface; regra do Motor fica para integração.

## F02 — Formalização

Categoria: Principal. Papéis: PF_1.

### Passo 1 — Formalização

- Objetivo: Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor. | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 1 PF e 0 PJ (PF_1); tipo GE código 1; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F03 — Formalização

Categoria: Principal. Papéis: PF_1, PF_2.

### Passo 1 — Formalização

- Objetivo: Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor. | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 2 PF e 0 PJ (PF_1, PF_2); tipo GE código 1; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F04 — Formalização

Categoria: Principal. Papéis: PF_1, PF_2, PF_3.

### Passo 1 — Formalização

- Objetivo: Uma ou mais PFs minoritárias; composição inválida. | Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor. | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 3 PF e 0 PJ (PF_1, PF_2, PF_3); tipo GE código 1; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F05 — Formalização

Categoria: Principal. Papéis: PJ_1, PJ_2.

### Passo 1 — Formalização

- Objetivo: Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PJ_2 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F06 — Formalização

Categoria: Principal. Papéis: PJ_1, PF_1.

### Passo 1 — Formalização

- Objetivo: Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 1; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PF_1 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F07 — Formalização

Categoria: Principal. Papéis: PJ_1, PF_1, PF_2.

### Passo 1 — Formalização

- Objetivo: Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 2 PF e 1 PJ (PJ_1, PF_1, PF_2); tipo GE código 1; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PF_1 50.00%, PF_2 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F08 — Formalização

Categoria: Principal. Papéis: PJ_1, PF_1, PF_2, PF_3.

### Passo 1 — Formalização

- Objetivo: Uma ou mais PFs minoritárias; composição inválida. | Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 3 PF e 1 PJ (PJ_1, PF_1, PF_2, PF_3); tipo GE código 1; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PF_1 50.00%, PF_2 25.00%, PF_3 25.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F09 — Formalização

Categoria: Principal. Papéis: PJ_1, PJ_2, PJ_3.

### Passo 1 — Formalização

- Objetivo: Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 0 PF e 2 PJ (PJ_1, PJ_2); tipo GE código 1; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PJ_3 100.00%; PJ_2 → PJ_3 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F10 — Formalização

Categoria: Principal. Papéis: PJ_1, PJ_2, PF_1.

### Passo 1 — Formalização

- Objetivo: Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 1 PF e 2 PJ (PJ_1, PJ_2, PF_1); tipo GE código 1; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PF_1 100.00%; PJ_2 → PF_1 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F11 — Formalização

Categoria: Principal. Papéis: PJ_1, PJ_2, PF_1, PF_2.

### Passo 1 — Formalização

- Objetivo: Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 2 PF e 2 PJ (PJ_1, PJ_2, PF_1, PF_2); tipo GE código 1; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PF_1 50.00%, PF_2 50.00%; PJ_2 → PF_1 50.00%, PF_2 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F12 — Formalização

Categoria: Principal. Papéis: PJ_1, PJ_2, PF_1, PF_2, PF_3.

### Passo 1 — Formalização

- Objetivo: Uma ou mais PFs minoritárias; composição inválida. | Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 3 PF e 2 PJ (PJ_1, PJ_2, PF_1, PF_2, PF_3); tipo GE código 1; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PF_1 50.00%, PF_2 25.00%, PF_3 25.00%; PJ_2 → PF_1 50.00%, PF_2 25.00%, PF_3 25.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F13 — Formalização

Categoria: Principal. Papéis: PJ_1, PJ_2, PJ_3, PJ_4.

### Passo 1 — Formalização

- Objetivo: Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 0 PF e 3 PJ (PJ_1, PJ_2, PJ_3); tipo GE código 1; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PJ_4 100.00%; PJ_2 → PJ_4 100.00%; PJ_3 → PJ_4 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F14 — Formalização

Categoria: Principal. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Formalização

- Objetivo: Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 1 PF e 3 PJ (PJ_1, PJ_2, PJ_3, PF_1); tipo GE código 1; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PF_1 100.00%; PJ_2 → PF_1 100.00%; PJ_3 → PF_1 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F15 — Formalização

Categoria: Principal. Papéis: PJ_1, PJ_2, PJ_3, PF_1, PF_2.

### Passo 1 — Formalização

- Objetivo: Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 2 PF e 3 PJ (PJ_1, PJ_2, PJ_3, PF_1, PF_2); tipo GE código 1; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PF_1 50.00%, PF_2 50.00%; PJ_2 → PF_1 50.00%, PF_2 50.00%; PJ_3 → PF_1 50.00%, PF_2 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F16 — Formalização

Categoria: Principal. Papéis: PJ_1, PJ_2, PJ_3, PF_1, PF_2, PF_3.

### Passo 1 — Formalização

- Objetivo: Uma ou mais PFs minoritárias; composição inválida. | Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 3 PF e 3 PJ (PJ_1, PJ_2, PJ_3, PF_1, PF_2, PF_3); tipo GE código 1; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PF_1 50.00%, PF_2 25.00%, PF_3 25.00%; PJ_2 → PF_1 50.00%, PF_2 25.00%, PF_3 25.00%; PJ_3 → PF_1 50.00%, PF_2 25.00%, PF_3 25.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F17 — Formalização

Categoria: Principal. Papéis: nenhum.

### Passo 1 — Formalização

- Objetivo: Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor. | aCompoGrpEconm=[]; teste negativo de entrada vazia; pode ser barrado antes do Motor. | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 0 PF e 0 PJ (sem componentes); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.
- Atenção: Pedido vazio: se a UI impedir envio, registrar cobertura de interface; regra do Motor fica para integração.

## F18 — Formalização

Categoria: Principal. Papéis: PF_1.

### Passo 1 — Formalização

- Objetivo: Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor. | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 1 PF e 0 PJ (PF_1); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F19 — Formalização

Categoria: Principal. Papéis: PF_1, PF_2.

### Passo 1 — Formalização

- Objetivo: Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor. | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 2 PF e 0 PJ (PF_1, PF_2); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F20 — Formalização

Categoria: Principal. Papéis: PF_1, PF_2, PF_3.

### Passo 1 — Formalização

- Objetivo: Uma ou mais PFs minoritárias; composição inválida. | Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor. | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 3 PF e 0 PJ (PF_1, PF_2, PF_3); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F21 — Formalização

Categoria: Principal. Papéis: PJ_1, PJ_2.

### Passo 1 — Formalização

- Objetivo: Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PJ_2 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F22 — Formalização

Categoria: Principal. Papéis: PJ_1, PF_1.

### Passo 1 — Formalização

- Objetivo: Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PF_1 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F23 — Formalização

Categoria: Principal. Papéis: PJ_1, PF_1, PF_2.

### Passo 1 — Formalização

- Objetivo: Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 2 PF e 1 PJ (PJ_1, PF_1, PF_2); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PF_1 50.00%, PF_2 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F24 — Formalização

Categoria: Principal. Papéis: PJ_1, PF_1, PF_2, PF_3.

### Passo 1 — Formalização

- Objetivo: Uma ou mais PFs minoritárias; composição inválida. | Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 3 PF e 1 PJ (PJ_1, PF_1, PF_2, PF_3); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PF_1 50.00%, PF_2 25.00%, PF_3 25.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F25 — Formalização

Categoria: Principal. Papéis: PJ_1, PJ_2, PJ_3.

### Passo 1 — Formalização

- Objetivo: Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 0 PF e 2 PJ (PJ_1, PJ_2); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PJ_3 100.00%; PJ_2 → PJ_3 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F26 — Formalização

Categoria: Principal. Papéis: PJ_1, PJ_2, PF_1.

### Passo 1 — Formalização

- Objetivo: Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 1 PF e 2 PJ (PJ_1, PJ_2, PF_1); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PF_1 100.00%; PJ_2 → PF_1 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F27 — Formalização

Categoria: Principal. Papéis: PJ_1, PJ_2, PF_1, PF_2.

### Passo 1 — Formalização

- Objetivo: Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 2 PF e 2 PJ (PJ_1, PJ_2, PF_1, PF_2); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PF_1 50.00%, PF_2 50.00%; PJ_2 → PF_1 50.00%, PF_2 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F28 — Formalização

Categoria: Principal. Papéis: PJ_1, PJ_2, PF_1, PF_2, PF_3.

### Passo 1 — Formalização

- Objetivo: Uma ou mais PFs minoritárias; composição inválida. | Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 3 PF e 2 PJ (PJ_1, PJ_2, PF_1, PF_2, PF_3); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PF_1 50.00%, PF_2 25.00%, PF_3 25.00%; PJ_2 → PF_1 50.00%, PF_2 25.00%, PF_3 25.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F29 — Formalização

Categoria: Principal. Papéis: PJ_1, PJ_2, PJ_3, PJ_4.

### Passo 1 — Formalização

- Objetivo: Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 0 PF e 3 PJ (PJ_1, PJ_2, PJ_3); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PJ_4 100.00%; PJ_2 → PJ_4 100.00%; PJ_3 → PJ_4 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F30 — Formalização

Categoria: Principal. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Formalização

- Objetivo: Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 1 PF e 3 PJ (PJ_1, PJ_2, PJ_3, PF_1); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PF_1 100.00%; PJ_2 → PF_1 100.00%; PJ_3 → PF_1 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F31 — Formalização

Categoria: Principal. Papéis: PJ_1, PJ_2, PJ_3, PF_1, PF_2.

### Passo 1 — Formalização

- Objetivo: Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 2 PF e 3 PJ (PJ_1, PJ_2, PJ_3, PF_1, PF_2); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PF_1 50.00%, PF_2 50.00%; PJ_2 → PF_1 50.00%, PF_2 50.00%; PJ_3 → PF_1 50.00%, PF_2 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F32 — Formalização

Categoria: Principal. Papéis: PJ_1, PJ_2, PJ_3, PF_1, PF_2, PF_3.

### Passo 1 — Formalização

- Objetivo: Uma ou mais PFs minoritárias; composição inválida. | Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 3 PF e 3 PJ (PJ_1, PJ_2, PJ_3, PF_1, PF_2, PF_3); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PF_1 50.00%, PF_2 25.00%, PF_3 25.00%; PJ_2 → PF_1 50.00%, PF_2 25.00%, PF_3 25.00%; PJ_3 → PF_1 50.00%, PF_2 25.00%, PF_3 25.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F33 — Formalização

Categoria: Principal. Papéis: nenhum.

### Passo 1 — Formalização

- Objetivo: Não há ramo de aprovação tipo 6 no código recuperado. | Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor. | aCompoGrpEconm=[]; teste negativo de entrada vazia; pode ser barrado antes do Motor. | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 0 PF e 0 PJ (sem componentes); tipo GE código 6; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.
- Atenção: Pedido vazio: se a UI impedir envio, registrar cobertura de interface; regra do Motor fica para integração.

## F34 — Formalização

Categoria: Principal. Papéis: PF_1.

### Passo 1 — Formalização

- Objetivo: Não há ramo de aprovação tipo 6 no código recuperado. | Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor. | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 1 PF e 0 PJ (PF_1); tipo GE código 6; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F35 — Formalização

Categoria: Principal. Papéis: PF_1, PF_2.

### Passo 1 — Formalização

- Objetivo: Não há ramo de aprovação tipo 6 no código recuperado. | Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor. | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 2 PF e 0 PJ (PF_1, PF_2); tipo GE código 6; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F36 — Formalização

Categoria: Principal. Papéis: PF_1, PF_2, PF_3.

### Passo 1 — Formalização

- Objetivo: Uma ou mais PFs minoritárias; composição inválida. | Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor. | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 3 PF e 0 PJ (PF_1, PF_2, PF_3); tipo GE código 6; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F37 — Formalização

Categoria: Principal. Papéis: PJ_1, PJ_2.

### Passo 1 — Formalização

- Objetivo: Não há ramo de aprovação tipo 6 no código recuperado. | Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 6; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PJ_2 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F38 — Formalização

Categoria: Principal. Papéis: PJ_1, PF_1.

### Passo 1 — Formalização

- Objetivo: Não há ramo de aprovação tipo 6 no código recuperado. | Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 6; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PF_1 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F39 — Formalização

Categoria: Principal. Papéis: PJ_1, PF_1, PF_2.

### Passo 1 — Formalização

- Objetivo: Não há ramo de aprovação tipo 6 no código recuperado. | Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 2 PF e 1 PJ (PJ_1, PF_1, PF_2); tipo GE código 6; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PF_1 50.00%, PF_2 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F40 — Formalização

Categoria: Principal. Papéis: PJ_1, PF_1, PF_2, PF_3.

### Passo 1 — Formalização

- Objetivo: Uma ou mais PFs minoritárias; composição inválida. | Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 3 PF e 1 PJ (PJ_1, PF_1, PF_2, PF_3); tipo GE código 6; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PF_1 50.00%, PF_2 25.00%, PF_3 25.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F41 — Formalização

Categoria: Principal. Papéis: PJ_1, PJ_2, PJ_3.

### Passo 1 — Formalização

- Objetivo: Não há ramo de aprovação tipo 6 no código recuperado. | Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 0 PF e 2 PJ (PJ_1, PJ_2); tipo GE código 6; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PJ_3 100.00%; PJ_2 → PJ_3 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F42 — Formalização

Categoria: Principal. Papéis: PJ_1, PJ_2, PF_1.

### Passo 1 — Formalização

- Objetivo: Não há ramo de aprovação tipo 6 no código recuperado. | Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 1 PF e 2 PJ (PJ_1, PJ_2, PF_1); tipo GE código 6; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PF_1 100.00%; PJ_2 → PF_1 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F43 — Formalização

Categoria: Principal. Papéis: PJ_1, PJ_2, PF_1, PF_2.

### Passo 1 — Formalização

- Objetivo: Não há ramo de aprovação tipo 6 no código recuperado. | Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 2 PF e 2 PJ (PJ_1, PJ_2, PF_1, PF_2); tipo GE código 6; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PF_1 50.00%, PF_2 50.00%; PJ_2 → PF_1 50.00%, PF_2 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F44 — Formalização

Categoria: Principal. Papéis: PJ_1, PJ_2, PF_1, PF_2, PF_3.

### Passo 1 — Formalização

- Objetivo: Uma ou mais PFs minoritárias; composição inválida. | Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 3 PF e 2 PJ (PJ_1, PJ_2, PF_1, PF_2, PF_3); tipo GE código 6; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PF_1 50.00%, PF_2 25.00%, PF_3 25.00%; PJ_2 → PF_1 50.00%, PF_2 25.00%, PF_3 25.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F45 — Formalização

Categoria: Principal. Papéis: PJ_1, PJ_2, PJ_3, PJ_4.

### Passo 1 — Formalização

- Objetivo: Não há ramo de aprovação tipo 6 no código recuperado. | Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 0 PF e 3 PJ (PJ_1, PJ_2, PJ_3); tipo GE código 6; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PJ_4 100.00%; PJ_2 → PJ_4 100.00%; PJ_3 → PJ_4 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F46 — Formalização

Categoria: Principal. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Formalização

- Objetivo: Não há ramo de aprovação tipo 6 no código recuperado. | Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 1 PF e 3 PJ (PJ_1, PJ_2, PJ_3, PF_1); tipo GE código 6; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PF_1 100.00%; PJ_2 → PF_1 100.00%; PJ_3 → PF_1 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F47 — Formalização

Categoria: Principal. Papéis: PJ_1, PJ_2, PJ_3, PF_1, PF_2.

### Passo 1 — Formalização

- Objetivo: Não há ramo de aprovação tipo 6 no código recuperado. | Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 2 PF e 3 PJ (PJ_1, PJ_2, PJ_3, PF_1, PF_2); tipo GE código 6; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PF_1 50.00%, PF_2 50.00%; PJ_2 → PF_1 50.00%, PF_2 50.00%; PJ_3 → PF_1 50.00%, PF_2 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## F48 — Formalização

Categoria: Principal. Papéis: PJ_1, PJ_2, PJ_3, PF_1, PF_2, PF_3.

### Passo 1 — Formalização

- Objetivo: Uma ou mais PFs minoritárias; composição inválida. | Cadastro válido, ativo e matriz se PJ. Novo código GE gerado pelo motor..
- Solicitação: 3 PF e 3 PJ (PJ_1, PJ_2, PJ_3, PF_1, PF_2, PF_3); tipo GE código 6; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: VALIDO_ATIVO_MATRIZ_SE_PJ.
- QSA: PJ_1 → PF_1 50.00%, PF_2 25.00%, PF_3 25.00%; PJ_2 → PF_1 50.00%, PF_2 25.00%, PF_3 25.00%; PJ_3 → PF_1 50.00%, PF_2 25.00%, PF_3 25.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## FX01 — Formalização

Categoria: Variante. Papéis: PJ_1, PF_1.

### Passo 1 — Formalização

- Objetivo: PJ já em GE ativo (GE_1).
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_1 → PF_1 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_em_outro_grupo. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## FX02 — Formalização

Categoria: Variante. Papéis: PJ_1, PF_1.

### Passo 1 — Formalização

- Objetivo: Indicador CNPJ inválido.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: cindcd_cnpj_valid = 0.
- QSA: PJ_1 → PF_1 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_ativo_receita. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## FX03 — Formalização

Categoria: Variante. Papéis: PJ_1, PF_1.

### Passo 1 — Formalização

- Objetivo: CNPJ inativo.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = INAPTA.
- QSA: PJ_1 → PF_1 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_ativo_receita. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## FX04 — Formalização

Categoria: Variante. Papéis: PJ_1, PF_1.

### Passo 1 — Formalização

- Objetivo: PJ filial.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rmtriz_flial_cnpj = 2.
- QSA: PJ_1 → PF_1 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_matriz. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## FX05 — Formalização

Categoria: Variante. Papéis: PJ_1, PF_1.

### Passo 1 — Formalização

- Objetivo: Natureza jurídica não permitida.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rnatur_jurid = Organização Religiosa.
- QSA: PJ_1 → PF_1 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_natureza_jurid. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## FX06 — Formalização

Categoria: Variante. Papéis: PJ_1, PF_1.

### Passo 1 — Formalização

- Objetivo: QSA com soma 90%.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_1 → PF_1 90.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_qsa. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## FX07 — Formalização

Categoria: Variante. Papéis: PJ_1, PF_1.

### Passo 1 — Formalização

- Objetivo: PF já ativa em GE_1.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_1 → PF_1 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cpf_em_outro_grupo. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## FX08 — Formalização

Categoria: Variante. Papéis: PJ_1, PF_1.

### Passo 1 — Formalização

- Objetivo: CPF com indicador inválido.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PF_1: cindcd_cpf_valid = 0.
- QSA: PJ_1 → PF_1 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cpf_ativo_receita. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## FX09 — Formalização

Categoria: Variante. Papéis: PJ_1, PF_1, PF_2.

### Passo 1 — Formalização

- Objetivo: CPF minoritário com 40%.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_1 → PF_1 40.00%, PF_2 60.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_socio_major_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## FX10 — Formalização

Categoria: Variante. Papéis: PJ_1, PJ_2, PF_1.

### Passo 1 — Formalização

- Objetivo: Propagação: uma PJ irregular recusa toda solicitação.
- Solicitação: 1 PF e 2 PJ (PJ_1, PJ_2, PF_1); tipo GE código 1; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_2: cindcd_cnpj_valid = 0.
- QSA: PJ_1 → PF_1 100.00%; PJ_2 → PF_1 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_status_componente_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## FX11 — Formalização → Formalização

Categoria: Variante. Papéis: PJ_1, PJ_2, PF_1, PJ_3, PF_2.

### Passo 1 — Formalização

- Objetivo: Duas solicitações de Formalização independentes devem produzir códigos distintos | Criar GE novo com chave de solicitação exclusiva. Comparar os códigos gerados nos dois pedidos..
- Solicitação: 1 PF e 2 PJ (PJ_1, PJ_2, PF_1); tipo GE código 1; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_1 → PF_1 100.00%; PJ_2 → PF_1 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: gera_codigo_grupo_formalizacao. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.
- Atenção: Preservar o primeiro GE até comparar os dois códigos gerados.

### Passo 2 — Formalização

- Objetivo: Segundo GE independente; não reutilizar cSoltcAtdmt. | Criar GE novo com chave de solicitação exclusiva. Comparar os códigos gerados nos dois pedidos..
- Solicitação: 1 PF e 1 PJ (PJ_3, PF_2); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_3 → PF_2 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: gera_codigo_grupo_formalizacao. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preservar estado do passo anterior; status NOT_RUN.
- Atenção: Preservar o primeiro GE até comparar os dois códigos gerados.
- Atenção: Preservar estado real do passo anterior; não restaurar baseline.

## FX12 — Formalização

Categoria: Variante. Papéis: PJ_1, PF_1.

### Passo 1 — Formalização

- Objetivo: Flag de CPF nula e sem resultado explícito de null.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PF_1: cindcd_cpf_valid = null.
- QSA: PJ_1 → PF_1 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cpf_ativo_receita. Fundamento: CRITERIO_FUNCIONAL_PROPOSTO.
- Execução: preparar condições iniciais; status NOT_RUN.

## FX13 — Formalização

Categoria: Variante. Papéis: PJ_1, PF_1.

### Passo 1 — Formalização

- Objetivo: Natureza jurídica nula.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rnatur_jurid = null.
- QSA: PJ_1 → PF_1 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_natureza_jurid. Fundamento: CRITERIO_FUNCIONAL_PROPOSTO.
- Execução: preparar condições iniciais; status NOT_RUN.

## FX14 — Formalização

Categoria: Variante. Papéis: PJ_1, PF_1.

### Passo 1 — Formalização

- Objetivo: QSA não encontrado.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 5; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_1 → .
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_qsa. Fundamento: CRITERIO_FUNCIONAL_PROPOSTO.
- Execução: preparar condições iniciais; status NOT_RUN.

