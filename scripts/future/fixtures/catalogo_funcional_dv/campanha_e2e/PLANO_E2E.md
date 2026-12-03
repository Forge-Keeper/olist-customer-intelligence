# Campanha E2E DV — seleção baseada em risco

## Objetivo
Homologar as quatro ações com massa única compatível com PSDC, sem fixar identidades no catálogo. Catálogo permanente: 217 cenários / 237 etapas. Seleção inicial proposta, não homologada: 106 cenários / 110 etapas principais. Não é autorização de execução.

| Trilha | Cenários | Etapas históricas |
|---|---:|---:|
| TECNICA | 33 | 46 |
| PRINCIPAL | 106 | 110 |
| REGRESSAO_CONDICIONAL | 70 | 73 |
| VALIDACAO_ACOPLADA | 8 | 8 |

## Escopo e método
- DV exclusivamente; Formalização, Inclusão, Exclusão, Unificação, sequências e persistência. Frontend indisponível: rota Backend somente quando contrato de entrada e disparo forem confirmados; cobertura de UI fica NOT_VERIFIED.
- Separar regra, condição de entrada, ação/processador, tipo de GE, cardinalidade, efeitos e dependências. Não tratar igualdade de nome de função como equivalência. Verificar código vigente, parâmetros, joins, filtros, chamada, propagação do resultado, eventos e persistência. Testar fronteiras distintas uma vez por implementação equivalente e pelo menos um caminho positivo/negativo relevante por consumidor. Sem prova, promover casos condicionais ou registrar aceite explícito de risco.
- Preservar limites 49,99/50/50,01 e soma QSA 99,99/100/100,01; nulo não equivale a ausência; manter estados cadastrais e responsabilidade distintos. Confirmar códigos dos tipos GE com contrato vigente. Não corrigir oráculos silenciosamente.
- Classificação individual em CLASSIFICACAO.json e MATRIZ_CLASSIFICACAO.md. Representante em regressão significa cobertura parcial/candidata, não substituição comprovada. Validação acoplada requer mesma observabilidade e estado.
- P03 tem divergência histórica PF/PJ: esclarecer antes da execução. C09 exige revisar transição cadastral e oráculo; B29/B36 exigem evidência da semântica de responsabilidade; se não for possível sem mudar fonte, segregar. Testes de troca E29/B32/EX05 são técnicos até confirmar contrato multi-ação. Nenhum cenário excluído do catálogo.

## Massa única
1. Inventariar fontes PF/PJ/QSA recebidas e confirmar compatibilidade PSDC; identificar responsabilidade, grupos/componentes e disponibilidade Backend. Medir perfis, chaves, duplicidades, nulidade, relacionamentos e cardinalidades.
2. Alocar globalmente papéis simbólicos, começando por perfis raros; preservar relações entre etapas e reservar dependências que possam interferir. Não reutilizar documentos entre solicitações independentes da campanha integrada. Reuso intencional apenas em trilha técnica autorizada. Não modificar PF/PJ/QSA/contratos de origem, não inventar identidades ou percentuais. Se um QSA equivalente atender à regra, documentar equivalência antes de flexibilizar.
3. Preparar ou selecionar grupos e componentes auxiliares compatíveis com cadastro e consumidores, somente com autorização. Uma carga inicial; dividir apenas se conflito comprovado não tiver solução de alocação. Não criar 21 tasks por padrão. Preservar estado entre passos; nenhuma restauração automática entre ações. Atualizações intermediárias só se necessárias, autorizadas e sem adulterar fonte.
4. Emitir matriz por cenário/etapa, participantes, documentos como texto, requisitos comprovados, grupo, esperado, rota, dependências, status de alocação e evidências. Separar payloads Backend de configuração de massas. Não inserir diretamente no Mongo sem confirmar estados iniciais, contrato, autorização, gatilho e idempotência.

## Execução e critérios
Gate: contrato, schema, disponibilidade, massa compatível, ausência de colisões, autorização DV, recuperação das tabelas auxiliares. Ordem funcional sugerida: smoke positivo das quatro ações; negativas e fronteiras; sequências; validações técnicas em execução separada. Não é sequência obrigatória de jobs. Para cada etapa validar decisão, motivo, efeitos esperados em resul_soltc, grupos/componentes, eventos e Backend/Mongo quando observáveis. Para reprovação, verificar ausência de efeitos indevidos. Verificar iPprioFato por componente quando contrato/implementação vigente suportar, inclusive retrocompatibilidade sem campo; domínio adicional a confirmar. Registrar PASS/FAIL/BLOCKED/NOT_RUN e NOT_VERIFIED por camada não observada; não confundir decisão do Motor com status do teste. Encerrar com cobertura por regra/ação/tipo, evidências, bloqueios e risco aceito.

## Arquivos
- ../*_CENARIOS.json e .md: catálogo integral, fonte de requisitos.
- CLASSIFICACAO.json: seleção e justificativas individuais.
- MATRIZ_CLASSIFICACAO.md: leitura humana de todos os casos.
- CAMPANHA_PRINCIPAL.json: especificações integrais selecionadas, com validações acopladas.
- PROMPT_GENIE.md: instrução autossuficiente de revisão e alocação.

Não executamos código, jobs ou testes; não alteramos tabelas. Seleção depende da confirmação do código vigente e da disponibilidade da nova massa.

## Fonte societária recebida — CCLUB

O Owner confirmou que registros com o mesmo `CCLUB` possuem ligação na massa fictícia. Colunas observadas: `CCLUB`, `DCAD_PSSOA`, `DULT_RENOV`, `DT_ATUL`, `PARTICIPACAO`, `CPF_CNPJ`, `FILIAL`, `DIGITO`.

- Usar CCLUB para agrupar relacionamentos e localizar estruturas societárias existentes. Confirmar a junção com o titular PJ no cadastro; não assumir que CCLUB seja código de GE nem que represente por si só o titular. CCLUB distintos podem compartilhar sócios.
- Hipótese de escala: PARTICIPACAO / 100 expressa percentual; 10000 = 100%, 5000 = 50%, 4999 = 49,99%, 5001 = 50,01%. Confirmar contrato antes de aplicar. Usar decimal exato, não float. Perfilamento: sócio único, 50/50, >=50%, <50%, soma 9999/10000/10001, QSA ausente, compartilhamento de sócios e relações PJ-PJ. Agregar somente após confirmar titular, vigência, granularidade e completude; não presumir ausência ou duplicidade pela amostra.
- Reconstruir documentos com CPF_CNPJ, FILIAL e DIGITO após confirmar tipo PF/PJ por junção cadastral, formatos e zeros à esquerda. Não inferir tipo apenas pela filial ou comprimento numérico. Validar correspondência com PSDC; não inventar nem corrigir documentos de origem.
- Alocar globalmente papéis e relações verificadas, reservando documentos, titulares, sócios compartilhados e vínculos que possam interferir. Preservar QSA original e percentuais. Não transformar relacionamento societário em vínculo de GE ativo sem evidência nas fontes de grupos/componentes.
- Gerar perfilamento agregado (sem expor documentos fora do ambiente autorizado), critérios de seleção, evidências e conflitos antes de alocar os 106 cenários principais. Manter massa única como objetivo; justificar qualquer separação. Se não existir perfil ou contrato confirmado, registrar bloqueio; não fabricar condições.
