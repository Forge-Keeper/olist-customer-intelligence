# Integração

18 cenários / 21 etapas. Planejamento funcional; não homologado. Papéis são variáveis locais de cada cenário, não identidades de cadastro.

## P01 — Inclusão

Categoria: Integração. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: Campos de processamento começam em OK / mensagem vazia | Referência: I01 | Manter dados-base, salvo estado do passo anterior. | Caso de referência: I01.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_qsa. Fundamento: CENARIO_MOTOR_DE_REFERENCIA.
- Execução: preparar condições iniciais; status NOT_RUN.

## P02 — Inclusão

Categoria: Integração. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: Recusa preserva motivo e data do retorno | Referência: I12 | Caso de referência: I12.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_ativo_receita. Fundamento: CENARIO_MOTOR_DE_REFERENCIA.
- Execução: preparar condições iniciais; status NOT_RUN.

## P03 — Formalização

Categoria: Integração. Papéis: PJ_1, PJ_2, PF_1.

### Passo 1 — Formalização

- Objetivo: Reprovar uma PF e propagar rejeição da Formalização | Referência: FX10 | Inconsistência de referência: descrição menciona PF, FX10 invalida PJ_2. Confirmar teste pretendido. | Caso de referência: FX10.
- Solicitação: 1 PF e 2 PJ (PJ_1, PJ_2, PF_1); tipo GE código 1; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_2: cindcd_cnpj_valid = 0.
- QSA: PJ_1 → PF_1 100.00%; PJ_2 → PF_1 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_status_componente_formalizacao. Fundamento: CENARIO_MOTOR_DE_REFERENCIA.
- Execução: preparar condições iniciais; status NOT_RUN.
- Pendência: Descrição indica PF; referência FX10 invalida PJ_2. Confirmar o alvo.

## P04 — Inclusão → Inclusão

Categoria: Integração. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: Múltiplas ações no mesmo documento sem colisão | Referência: C06 | Preparar estado inicial autorizado. | C06 contém duas Inclusões, não ações distintas. Confirmar variante de correlação. | Manter dados-base, salvo estado do passo anterior. | Caso de referência: C06.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_cnpj_em_outro_grupo. Fundamento: CENARIO_MOTOR_DE_REFERENCIA.
- Execução: preparar condições iniciais; status NOT_RUN.
- Pendência: C06 possui duas Inclusões; definir variante de ações no mesmo pedido.

### Passo 2 — Inclusão

- Objetivo: Múltiplas ações no mesmo documento sem colisão | Referência: C06 | Preservar estado efetivo após o passo 1. | C06 contém duas Inclusões, não ações distintas. Confirmar variante de correlação. | Manter dados-base, salvo estado do passo anterior. | Confirmar se o teste exige pedidos distintos ou ações no mesmo pedido. | Caso de referência: C06.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_em_outro_grupo. Fundamento: CENARIO_MOTOR_DE_REFERENCIA.
- Execução: preservar estado do passo anterior; status NOT_RUN.
- Pendência: C06 possui duas Inclusões; definir variante de ações no mesmo pedido.
- Atenção: Preservar estado real do passo anterior; não restaurar baseline.
- Atenção: Usar a estratégia de correlação/concorrência confirmada, não inferir a ordem dos resultados.

## P05 — Inclusão → Inclusão

Categoria: Integração. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: Mesmo documento em solicitações diferentes | Referência: C06 | Preparar estado inicial autorizado. | Manter dados-base, salvo estado do passo anterior. | Caso de referência: C06.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_cnpj_em_outro_grupo. Fundamento: CENARIO_MOTOR_DE_REFERENCIA.
- Execução: preparar condições iniciais; status NOT_RUN.
- Pendência: Confirmar isolamento entre pedidos distintos e ausência de efeitos concorrentes.

### Passo 2 — Inclusão

- Objetivo: Mesmo documento em solicitações diferentes | Referência: C06 | Preservar estado efetivo após o passo 1. | Manter dados-base, salvo estado do passo anterior. | Confirmar se o teste exige pedidos distintos ou ações no mesmo pedido. | Caso de referência: C06.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_em_outro_grupo. Fundamento: CENARIO_MOTOR_DE_REFERENCIA.
- Execução: preservar estado do passo anterior; status NOT_RUN.
- Pendência: Confirmar isolamento entre pedidos distintos e ausência de efeitos concorrentes.
- Atenção: Preservar estado real do passo anterior; não restaurar baseline.
- Atenção: Usar a estratégia de correlação/concorrência confirmada, não inferir a ordem dos resultados.

## P06 — Inclusão

Categoria: Integração. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: MERGE por _id e cSoltcAtdmt | Referência: I01 | Manter dados-base, salvo estado do passo anterior. | Caso de referência: I01.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_qsa. Fundamento: CENARIO_MOTOR_DE_REFERENCIA.
- Execução: preparar condições iniciais; status NOT_RUN.

## P07 — Inclusão

Categoria: Integração. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: Solicitação sem destino no MERGE | Referência: I01 | Manter dados-base, salvo estado do passo anterior. | Injetar ausência de destino do MERGE; não é um terceiro resultado do Motor. | Caso de referência: I01.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_qsa. Fundamento: CENARIO_MOTOR_DE_REFERENCIA.
- Execução: preparar condições iniciais; status NOT_RUN.
- Pendência: Definir injeção autorizada de ausência de destino no MERGE.

## P08 — Unificação

Categoria: Integração. Papéis: PJ_1, PF_1, PJ_2, PJ_3, PJ_4, PF_2, PJ_5.

### Passo 1 — Unificação

- Objetivo: Seleção do primário em Unificação | Referência: U01 | Caso de referência: U01.
- Solicitação: 1 PF e 2 PJ (PJ_1, PF_1, PJ_2); tipo GE código 1; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_3 → PF_2 50.00%, PF_1 50.00%; PJ_4 → PF_2 50.00%, PF_1 50.00%; PJ_1 → PF_2 50.00%, PF_1 50.00%; PJ_2 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_3, PJ_4, PF_2; secundário PJ_1, PF_1, PJ_2; condições adicionais GE_2 PJ_2 VINCULO_PRESENTE; GE_2 PJ_5 VINCULO_AUSENTE.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_composicao_grupo_economico. Fundamento: CENARIO_MOTOR_DE_REFERENCIA.
- Execução: preparar condições iniciais; status NOT_RUN.

## P09 — Exclusão

Categoria: Integração. Papéis: PJ_1, PF_1.

### Passo 1 — Exclusão

- Objetivo: Cancelar grupo e componentes no consumidor | Referência: E20 | Caso de referência: E20.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 5; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário PJ_1, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: PJ_1 exclusão.
- Resultado esperado: APROVADO. Regra: cancelamento_ge_sem_pj. Fundamento: CENARIO_MOTOR_DE_REFERENCIA.
- Execução: preparar condições iniciais; status NOT_RUN.

## P10 — Exclusão

Categoria: Integração. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Exclusão

- Objetivo: Excluir componente e preservar GE | Referência: E01 | Caso de referência: E01.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1, PJ_1; secundário não especificado; condições adicionais GE_1 PJ_1 VINCULO_PRESENTE.
- Ações no mesmo pedido: PJ_1 exclusão.
- Resultado esperado: APROVADO. Regra: exclusao_pj_parcial. Fundamento: CENARIO_MOTOR_DE_REFERENCIA.
- Execução: preparar condições iniciais; status NOT_RUN.

## P11 — Inclusão

Categoria: Integração. Papéis: PJ_1, PF_1, PJ_2, PJ_3, PF_2.

### Passo 1 — Inclusão

- Objetivo: Adicionar PF+PJ, apenas um UPDATE de GE | Referência: I17 | Caso de referência: I17.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_1 → PJ_3 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_2; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_socio_major. Fundamento: CENARIO_MOTOR_DE_REFERENCIA.
- Execução: preparar condições iniciais; status NOT_RUN.

## P12 — Unificação

Categoria: Integração. Papéis: PJ_1, PF_1, PJ_2, PJ_3, PF_2.

### Passo 1 — Unificação

- Objetivo: Componente já presente no primário | Referência: U19 | Caso de referência: U19.
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 1; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_2 → PF_2 50.00%, PF_1 50.00%; PJ_3 → PF_2 50.00%, PF_1 50.00%; PJ_1 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_2; secundário PJ_1, PF_1; condições adicionais GE_2 PJ_2 VINCULO_PRESENTE.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: left_anti_componentes_unificacao. Fundamento: CENARIO_MOTOR_DE_REFERENCIA.
- Execução: preparar condições iniciais; status NOT_RUN.

## P13 — Inclusão

Categoria: Integração. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: Reexecutar a mesma solicitação sem evento duplicado | Referência: I01 | Criar uma solicitação e reexecutar com os mesmos _id e cSoltcAtdmt; não criar outro pedido. | Manter dados-base, salvo estado do passo anterior. | Caso de referência: I01.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_qsa. Fundamento: CENARIO_MOTOR_DE_REFERENCIA.
- Execução: preparar condições iniciais; status NOT_RUN.
- Atenção: Reprocessar os mesmos identificadores; não criar nova solicitação.

## P14 — Inclusão → Inclusão

Categoria: Integração. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: Executar duas solicitações concorrentes | Referência: C06 | Executar dois pedidos distintos concorrentemente no mesmo snapshot. Esperado do par: um APROVADO e um REPROVADO; não predeterminar qual vence. | Caso de referência: C06.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO + REPROVADO sem atribuição prévia. Regra: valida_cnpj_em_outro_grupo. Fundamento: CENARIO_MOTOR_DE_REFERENCIA.
- Execução: preparar condições iniciais; status NOT_RUN.
- Atenção: Preparar uma vez; enviar dois pedidos em paralelo. Não atribuir aprovação a um pedido específico antes da execução.

### Passo 2 — Inclusão

- Objetivo: Executar duas solicitações concorrentes | Referência: C06 | Executar dois pedidos distintos concorrentemente no mesmo snapshot. Esperado do par: um APROVADO e um REPROVADO; não predeterminar qual vence. | Caso de referência: C06.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO + REPROVADO sem atribuição prévia. Regra: valida_cnpj_em_outro_grupo. Fundamento: CENARIO_MOTOR_DE_REFERENCIA.
- Execução: preservar estado do passo anterior; status NOT_RUN.
- Atenção: Preparar uma vez; enviar dois pedidos em paralelo. Não atribuir aprovação a um pedido específico antes da execução.
- Atenção: Usar a estratégia de correlação/concorrência confirmada, não inferir a ordem dos resultados.

## P15 — Inclusão

Categoria: Integração. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: Falha após MERGE e antes dos eventos | Referência: I01 | Manter dados-base, salvo estado do passo anterior. | Injetar falha após MERGE e antes dos eventos. | Caso de referência: I01.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_qsa. Fundamento: CENARIO_MOTOR_DE_REFERENCIA.
- Execução: preparar condições iniciais; status NOT_RUN.
- Pendência: Definir injeção autorizada de falha após MERGE e antes de eventos.

## P16 — Inclusão

Categoria: Integração. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: Evento sem correspondente ativo | Referência: I01 | Manter dados-base, salvo estado do passo anterior. | Injetar evento sem vínculo ativo correspondente. | Caso de referência: I01.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_qsa. Fundamento: CENARIO_MOTOR_DE_REFERENCIA.
- Execução: preparar condições iniciais; status NOT_RUN.
- Pendência: Definir injeção autorizada de evento sem vínculo ativo.

## P17 — Inclusão

Categoria: Integração. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: Roteamento DV/HO sem acesso ao produtivo | Referência: I01 | Manter dados-base, salvo estado do passo anterior. | Validar isolamento e roteamento DV/HO; nunca acessar PR. | Caso de referência: I01.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_qsa. Fundamento: CENARIO_MOTOR_DE_REFERENCIA.
- Execução: preparar condições iniciais; status NOT_RUN.
- Atenção: Conferir roteamento de todos os sistemas; não executar em PR.

## P18 — Inclusão

Categoria: Integração. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: Decisão correta na interface e bases persistidas | Referência: I01 | Manter dados-base, salvo estado do passo anterior. | Conferir retorno no frontend/backend e nas bases. | Caso de referência: I01.
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_qsa. Fundamento: CENARIO_MOTOR_DE_REFERENCIA.
- Execução: preparar condições iniciais; status NOT_RUN.

