# Fronteiras e condições especiais

36 cenários / 36 etapas. Planejamento funcional; não homologado. Papéis são variáveis locais de cada cenário, não identidades de cadastro.

## B01 — Inclusão

Categoria: Limite. Papéis: PF_1, PJ_1, PJ_2, PF_2.

### Passo 1 — Inclusão

- Objetivo: CPF >=50% limite inclusivo | Confirmar a condição na fonte disponível..
- Solicitação: 1 PF e 0 PJ (PF_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_1 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_1, PJ_2, PF_2; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_socio_major. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## B02 — Inclusão

Categoria: Limite. Papéis: PF_1, PJ_1, PJ_2, PF_2.

### Passo 1 — Inclusão

- Objetivo: CPF 49,99% | Confirmar a condição na fonte disponível..
- Solicitação: 1 PF e 0 PJ (PF_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_1 → PF_2 50.01%, PF_1 49.99%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_1, PJ_2, PF_2; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_socio_major. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## B03 — Inclusão

Categoria: Limite. Papéis: PF_1, PJ_1, PJ_2, PF_2.

### Passo 1 — Inclusão

- Objetivo: CPF 50,01% | Confirmar a condição na fonte disponível..
- Solicitação: 1 PF e 0 PJ (PF_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_1 → PF_2 49.99%, PF_1 50.01%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_1, PJ_2, PF_2; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_socio_major. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## B04 — Inclusão

Categoria: Limite. Papéis: PF_1, PJ_1, PJ_2, PF_2.

### Passo 1 — Inclusão

- Objetivo: CPF 0% ausente do QSA | Confirmar a condição na fonte disponível..
- Solicitação: 1 PF e 0 PJ (PF_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_1 → PF_2 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_1, PJ_2, PF_2; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_socio_major. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## B05 — Inclusão

Categoria: Limite. Papéis: PF_1, PJ_1, PJ_2, PF_2.

### Passo 1 — Inclusão

- Objetivo: CPF com indicador nulo | Confirmar a condição na fonte disponível..
- Solicitação: 1 PF e 0 PJ (PF_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PF_1: cindcd_cpf_valid = null.
- QSA: PJ_1 → PF_2 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_1, PJ_2, PF_2; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cpf_ativo_receita. Fundamento: CRITERIO_FUNCIONAL_PROPOSTO.
- Execução: preparar condições iniciais; status NOT_RUN.

## B06 — Inclusão

Categoria: Limite. Papéis: PF_1, PJ_1, PJ_2, PF_2.

### Passo 1 — Inclusão

- Objetivo: CPF não cadastrado; join vazio | Confirmar a condição na fonte disponível..
- Solicitação: 1 PF e 0 PJ (PF_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PF_1: remover_cadastro = true.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_1, PJ_2, PF_2; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: ORACULO_CPF_AUSENTE. Fundamento: CRITERIO_FUNCIONAL_PROPOSTO.
- Execução: preparar condições iniciais; status NOT_RUN.

## B07 — Inclusão

Categoria: Limite. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: CNPJ matriz e ativo; positivo base | Confirmar a condição na fonte disponível. | Campo rscit reproduzido do catálogo; conferir nome físico..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rscit = ATIVA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_cnpj_ativo_receita. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.
- Atenção: Campo rscit é alias textual; confirmar mapeamento para situação cadastral.

## B08 — Inclusão

Categoria: Limite. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: CNPJ com validade 0 | Confirmar a condição na fonte disponível..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: cindcd_cnpj_valid = 0.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_ativo_receita. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## B09 — Inclusão

Categoria: Limite. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: CNPJ INAPTA | Confirmar a condição na fonte disponível..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = INAPTA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_ativo_receita. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## B10 — Inclusão

Categoria: Limite. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: CNPJ BAIXADA | Confirmar a condição na fonte disponível..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_ativo_receita. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## B11 — Inclusão

Categoria: Limite. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: PJ filial | Confirmar a condição na fonte disponível..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rmtriz_flial_cnpj = 2.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_matriz. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## B12 — Inclusão

Categoria: Limite. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: Natureza jurídica não permitida | Confirmar a condição na fonte disponível..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rnatur_jurid = Organização Religiosa.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_natureza_jurid. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## B13 — Inclusão

Categoria: Limite. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: Natureza jurídica nula | Confirmar a condição na fonte disponível..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rnatur_jurid = null.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_natureza_jurid. Fundamento: CRITERIO_FUNCIONAL_PROPOSTO.
- Execução: preparar condições iniciais; status NOT_RUN.

## B14 — Inclusão

Categoria: Limite. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: Empresa sem registro QSA | Confirmar a condição na fonte disponível..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_1 → .
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_qsa. Fundamento: CRITERIO_FUNCIONAL_PROPOSTO.
- Execução: preparar condições iniciais; status NOT_RUN.

## B15 — Inclusão

Categoria: Limite. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: QSA soma 99,99% | Confirmar a condição na fonte disponível..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_1 → PJ_3 99.99%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_qsa. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## B16 — Inclusão

Categoria: Limite. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: QSA soma exatamente 100% | Confirmar a condição na fonte disponível..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_1 → PJ_3 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_qsa. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## B17 — Inclusão

Categoria: Limite. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: QSA soma 100,01% | Confirmar a condição na fonte disponível..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_1 → PJ_3 100.01%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_qsa. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## B18 — Inclusão

Categoria: Limite. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: Sócio PJ controladora | Confirmar a condição na fonte disponível..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_1 → PJ_3 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_qsa. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## B19 — Inclusão

Categoria: Limite. Papéis: PF_1, PJ_1, PJ_2, PF_2.

### Passo 1 — Inclusão

- Objetivo: PF duplicada no QSA | Confirmar a condição na fonte disponível..
- Solicitação: 1 PF e 0 PJ (PF_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_1 → PF_1 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_1, PJ_2, PF_2; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_socio_major. Fundamento: CRITERIO_FUNCIONAL_PROPOSTO.
- Execução: preparar condições iniciais; status NOT_RUN.

## B20 — Unificação

Categoria: Limite. Papéis: PJ_1, PF_1, PJ_2, PJ_3, PF_2, PJ_4.

### Passo 1 — Unificação

- Objetivo: Controle indireto PJ-PJ; sem PF comum demonstrada | Confirmar a condição na fonte disponível. | Secundário(s) inferido(s) dos vínculos ativos; confirmar no pedido..
- Solicitação: 1 PF e 1 PJ (PJ_1, PF_1); tipo GE código 1; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_2 → PJ_4 100.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_2; secundário PJ_1, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_unificacao. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.
- Pendência: Confirmar GE secundário inferido a partir dos vínculos.

## B21 — Inclusão

Categoria: Limite. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: CNPJ já está em GE_2 | Confirmar a condição na fonte disponível. | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_em_outro_grupo. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## B22 — Inclusão

Categoria: Limite. Papéis: PF_1, PJ_1, PJ_2.

### Passo 1 — Inclusão

- Objetivo: PF já está no próprio GE | Confirmar a condição na fonte disponível. | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 1 PF e 0 PJ (PF_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_1, PJ_2, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cpf_em_outro_grupo. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## B23 — Inclusão

Categoria: Limite. Papéis: PF_1, PJ_1, PJ_2, PF_2, PF_3.

### Passo 1 — Inclusão

- Objetivo: PF em Gerencial apesar do controle | Confirmar a condição na fonte disponível..
- Solicitação: 1 PF e 0 PJ (PF_1); tipo GE código 6; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_2 → PF_3 50.00%, PF_1 50.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_1, PJ_2, PF_2; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_socios_sao_pf. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## B24 — Formalização

Categoria: Limite. Papéis: PF_1.

### Passo 1 — Formalização

- Objetivo: Formalização sem PJ | Confirmar a condição na fonte disponível. | Tipo de GE não definido no catálogo; preencher antes de executar. | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 1 PF e 0 PJ (PF_1); tipo GE código a definir/não aplicável; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.
- Pendência: Definir tipo de GE antes do envio.

## B25 — Formalização

Categoria: Limite. Papéis: PJ_1.

### Passo 1 — Formalização

- Objetivo: Formalização sem PF | Confirmar a condição na fonte disponível. | Tipo de GE não definido no catálogo; preencher antes de executar. | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código a definir/não aplicável; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.
- Pendência: Definir tipo de GE antes do envio.

## B26 — Formalização

Categoria: Limite. Papéis: PJ_1, PF_1, PF_2, PF_3.

### Passo 1 — Formalização

- Objetivo: Formalização com três PFs | Confirmar a condição na fonte disponível. | Tipo de GE não definido no catálogo; preencher antes de executar..
- Solicitação: 3 PF e 1 PJ (PJ_1, PF_1, PF_2, PF_3); tipo GE código a definir/não aplicável; alvo novo ou não aplicável; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: PJ_1 → PF_1 50.00%, PF_2 25.00%, PF_3 25.00%.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário não especificado; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_formalizacao. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.
- Pendência: Definir tipo de GE antes do envio.

## B27 — Exclusão

Categoria: Limite. Papéis: PJ_1, PJ_2, PF_1.

### Passo 1 — Exclusão

- Objetivo: Contrato aberto bloqueia exclusão | Confirmar a condição na fonte disponível..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: EXIGIR_ATIVA (flag true).
- Vínculos iniciais: primário PJ_1, PJ_2, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_responsabilidade. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## B28 — Exclusão

Categoria: Limite. Papéis: PJ_1, PJ_2, PF_1.

### Passo 1 — Exclusão

- Objetivo: Ausência de contrato permite excluir PJ BAIXADA | Confirmar a condição na fonte disponível..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário PJ_1, PJ_2, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_cnpj_responsabilidade. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## B29 — Exclusão

Categoria: Limite. Papéis: PJ_1, PJ_2, PF_1.

### Passo 1 — Exclusão

- Objetivo: Operação encerrada não representa responsabilidade ativa | Confirmar a condição na fonte disponível..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: ULTIMA_VERSAO_D (flag false).
- Vínculos iniciais: primário PJ_1, PJ_2, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: APROVADO. Regra: valida_cnpj_responsabilidade. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## B30 — Exclusão

Categoria: Limite. Papéis: PJ_1, PJ_2, PF_1.

### Passo 1 — Exclusão

- Objetivo: Última versão de contrato excluída | Confirmar a condição na fonte disponível..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: INDEFINIDO (flag null).
- Vínculos iniciais: primário PJ_1, PJ_2, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_responsabilidade. Fundamento: CRITERIO_FUNCIONAL_PROPOSTO.
- Execução: preparar condições iniciais; status NOT_RUN.
- Pendência: Flag nula não é produzida por isNotNull(); revisar cenário e regra vigente.

## B31 — Exclusão

Categoria: Limite. Papéis: PJ_1, PJ_2, PF_1.

### Passo 1 — Exclusão

- Objetivo: PJ ATIVA sem ação 2 | Confirmar a condição na fonte disponível..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = ATIVA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: SEM_REGISTRO (flag false).
- Vínculos iniciais: primário PJ_1, PJ_2, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: PJ_1 exclusão.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_baixado. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.

## B32 — Exclusão

Categoria: Limite. Papéis: PJ_1, PJ_2, PF_1.

### Passo 1 — Exclusão

- Objetivo: Exclusão + Inclusão do mesmo componente | Confirmar a condição na fonte disponível. | Obrigatório: ação 2 do mesmo documento na mesma solicitação. GE destino não definido no catálogo..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = ATIVA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: EXIGIR_ATIVA (flag true).
- Vínculos iniciais: primário PJ_1, PJ_2, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: PJ_1 inclusão.
- Resultado esperado: APROVADO. Regra: flag_troca_componente. Fundamento: CRITERIO_FUNCIONAL_PROPOSTO.
- Execução: preparar condições iniciais; status NOT_RUN.
- Pendência: Confirmar regra de troca e GE destino da Inclusão no mesmo pedido.

## B33 — Unificação

Categoria: Limite. Papéis: PJ_1, PJ_2, PF_1, PJ_3, PF_2.

### Passo 1 — Unificação

- Objetivo: Primário Isolado 1 PJ com composição exigida >=2 | Confirmar a condição na fonte disponível. | Manter dados-base, salvo estado do passo anterior. | Secundário(s) inferido(s) dos vínculos ativos; confirmar no pedido..
- Solicitação: 1 PF e 2 PJ (PJ_1, PJ_2, PF_1); tipo GE código 5; alvo GE_1; secundários GE_2.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_3, PF_2; secundário PJ_1, PJ_2, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_grupo_economico. Fundamento: REGRA_DO_CODIGO_RECUPERADO.
- Execução: preparar condições iniciais; status NOT_RUN.
- Pendência: Confirmar GE secundário inferido a partir dos vínculos.

## B34 — Unificação

Categoria: Limite. Papéis: PJ_1, PF_1, PJ_2, PJ_3, PF_2, PJ_4, PJ_5, PF_3.

### Passo 1 — Unificação

- Objetivo: Unificação de três GEs, migração e parcialidade | Confirmar a condição na fonte disponível. | Manter dados-base, salvo estado do passo anterior. | Secundário(s) inferido(s) dos vínculos ativos; confirmar no pedido..
- Solicitação: 2 PF e 3 PJ (PJ_1, PF_1, PJ_2, PJ_3, PF_2); tipo GE código 1; alvo GE_1; secundários GE_2, GE_3.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_4, PJ_5, PF_3; secundário PJ_1, PF_1; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_composicao_unificacao. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.
- Pendência: Confirmar GEs secundários inferidos a partir dos vínculos.

## B35 — Inclusão

Categoria: Limite. Papéis: PJ_1, PJ_2, PJ_3, PF_1.

### Passo 1 — Inclusão

- Objetivo: Mesmo documento repetido em um lote | Confirmar a condição na fonte disponível. | Manter dados-base, salvo estado do passo anterior..
- Solicitação: 0 PF e 2 PJ (PJ_1, PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: sem condição específica.
- Vínculos iniciais: primário PJ_2, PJ_3, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: ORACULO_DEDUPLICACAO_SOLICITACAO. Fundamento: HIPOTESE_FUNCIONAL_A_HOMOLOGAR.
- Execução: preparar condições iniciais; status NOT_RUN.

## B36 — Exclusão

Categoria: Limite. Papéis: PJ_1, PJ_2, PF_1.

### Passo 1 — Exclusão

- Objetivo: Contrato vence no instante de execução | Confirmar a condição na fonte disponível..
- Solicitação: 0 PF e 1 PJ (PJ_1); tipo GE código 1; alvo GE_1; secundários nenhum.
- Cadastro: conforme condições do cenário; demais atributos a confirmar; PJ_1: rsit_docto_recta = BAIXADA.
- QSA: sem condição QSA explícita nesta etapa.
- Responsabilidade: PJ_1: VENCIMENTO_A_CONFIRMAR (flag undefined) data 2026-11-19.
- Vínculos iniciais: primário PJ_1, PJ_2, PF_1; secundário não especificado; condições adicionais nenhuma.
- Ações no mesmo pedido: sem condição adicional.
- Resultado esperado: REPROVADO. Regra: valida_cnpj_responsabilidade. Fundamento: CRITERIO_FUNCIONAL_PROPOSTO.
- Execução: preparar condições iniciais; status NOT_RUN.
- Pendência: Preparação recuperada não filtra vencimento; confirmar contrato e oráculo antes de alterar.

