# Catálogo funcional independente de cadastro — DV

217 cenários, 237 etapas. Derivado do catálogo funcional 4.0.0, preservando IDs de cenários, regras, oráculos históricos, sequências e pendências. Não é uma homologação nem uma alocação de massa.

| Cobertura | Cenários | Etapas | Arquivos |
|---|---:|---:|---|
| Formalização | 62 | 63 | F_CENARIOS.md / .json |
| Inclusão | 20 | 20 | I_CENARIOS.md / .json |
| Exclusão | 35 | 35 | E_CENARIOS.md / .json |
| Unificação | 30 | 30 | U_CENARIOS.md / .json |
| Fronteiras e condições especiais | 36 | 36 | B_CENARIOS.md / .json |
| Sequências | 16 | 32 | C_CENARIOS.md / .json |
| Integração | 18 | 21 | P_CENARIOS.md / .json |

## Como utilizar
- PF_1, PJ_1 e GE_1 são papéis simbólicos locais ao cenário. O mesmo papel em etapas diferentes significa a mesma entidade; papéis distintos exigem entidades distintas salvo duplicação intencional explicitada.
- Selecionar perfis no cadastro recebido compatível com PSDC. Não fabricar documentos, nem editar cadastro PF/PJ ou QSA de origem para satisfazer condições. Condições de cadastro, responsabilidade, QSA e vínculos são requisitos de seleção, não comandos de UPDATE.
- Códigos de tipo GE foram preservados numericamente; confirmar associação Normal/Isolado/Gerencial no contrato vigente antes da alocação. Nulos não autorizam inventar tipo.
- QSA e composição histórica foram convertidos em condições de referência; validar se exigência exata ou equivalente é suficiente para a regra. Uma condição ausente não implica ausência de registros.
- Conferir disponibilidade de responsabilidade e grupos/componentes, além de PF/PJ/QSA; se fontes não disponíveis, classificar como bloqueado. Preparar massas auxiliares somente quando autorizado e compatível com PSDC.
- Não reutilizar documento em solicitações distintas na mesma rodada integrada. Casos que exigem reuso/concorrência/duplicata devem ser segregados em ensaio autorizado. Preservar estado entre passos; resolver GE gerado dinamicamente.
- Reavaliar divisão em rodadas somente após medir disponibilidade. Não impor as antigas 21 rodadas. Preservar todos os cenários; indisponibilidade não é motivo para excluir cobertura.
- Oráculos são históricos, não garantias: revisar divergências e hipóteses com código e contrato vigentes; não trocar resultados silenciosamente. Todos NOT_RUN.
- Casos negativos sem cadastro, NULL, falhas técnicas ou ausência de grupo podem exigir teste isolado, sem adulterar fontes ou enviar pedidos inválidos ao fluxo normal.

Os JSONs são declarativos e não são diretamente compatíveis com o materializador anterior. Os MDs são a descrição humana das mesmas etapas. Não há execução de jobs nem alteração de tabelas.

## Fonte societária recebida — CCLUB

O Owner confirmou que registros com o mesmo `CCLUB` possuem ligação na massa fictícia. Colunas observadas: `CCLUB`, `DCAD_PSSOA`, `DULT_RENOV`, `DT_ATUL`, `PARTICIPACAO`, `CPF_CNPJ`, `FILIAL`, `DIGITO`.

- Usar CCLUB para agrupar relacionamentos e localizar estruturas societárias existentes. Confirmar a junção com o titular PJ no cadastro; não assumir que CCLUB seja código de GE nem que represente por si só o titular. CCLUB distintos podem compartilhar sócios.
- Hipótese de escala: PARTICIPACAO / 100 expressa percentual; 10000 = 100%, 5000 = 50%, 4999 = 49,99%, 5001 = 50,01%. Confirmar contrato antes de aplicar. Usar decimal exato, não float. Perfilamento: sócio único, 50/50, >=50%, <50%, soma 9999/10000/10001, QSA ausente, compartilhamento de sócios e relações PJ-PJ. Agregar somente após confirmar titular, vigência, granularidade e completude; não presumir ausência ou duplicidade pela amostra.
- Reconstruir documentos com CPF_CNPJ, FILIAL e DIGITO após confirmar tipo PF/PJ por junção cadastral, formatos e zeros à esquerda. Não inferir tipo apenas pela filial ou comprimento numérico. Validar correspondência com PSDC; não inventar nem corrigir documentos de origem.
- Alocar globalmente papéis e relações verificadas, reservando documentos, titulares, sócios compartilhados e vínculos que possam interferir. Preservar QSA original e percentuais. Não transformar relacionamento societário em vínculo de GE ativo sem evidência nas fontes de grupos/componentes.
- Gerar perfilamento agregado (sem expor documentos fora do ambiente autorizado), critérios de seleção, evidências e conflitos antes de alocar os 106 cenários principais. Manter massa única como objetivo; justificar qualquer separação. Se não existir perfil ou contrato confirmado, registrar bloqueio; não fabricar condições.
