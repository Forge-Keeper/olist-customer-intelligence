# Campanha de testes — DV

A revisão v1.5, na pasta `revisao_dv/`, é o planejamento vigente. Os arquivos da v1.4 na pasta original são históricos e não devem ser utilizados na preparação ou submissão de solicitações.

## Arquivos vigentes
- `revisao_dv/docs/PLANO_TESTES_DV.md`: escopo e critérios de aceite.
- `revisao_dv/docs/RESUMO_COBERTURA_POR_RODADA.md`: lista de casos por rodada, objetivo e impedimentos.
- `revisao_dv/docs/Matriz_Testes_DV_v1.5.xlsx`: planilha vigente (resumo, matriz e orientações).
- `revisao_dv/docs/MATRIZ_TESTES_DV.csv`: 237 etapas e detalhes das condições.
- `revisao_dv/docs/RESUMO_RODADAS.csv`: dimensionamento.
- `revisao_dv/dados/rodadas/`: 21 rodadas integradas R e 6 conjuntos de ensaios isolados T, exclusivamente DV.
- `revisao_dv/materializar_rodada.py`: materialização das três massas auxiliares a partir das três listas fixas, sem escrita.
- `revisao_dv/docs/INTEGRACAO_DV.md`: roteiro e condições de execução.

217 casos, 237 etapas, 174 casos integrados e 43 isolados. Conferência após publicação: os 27 arquivos foram lidos, 217 casos e 237 etapas contabilizados; 367 ocorrências de documentos nas rodadas integradas, zero duplicações documentais na mesma rodada. A trilha isolada não contém componentes para submissão. Nenhum teste funcional executado. A disponibilidade e liberação dos documentos entre rodadas, a flag de responsabilidade e a integração física ainda exigem validação.
