# Auditoria cadastral PF — 30/11/2026

Escopo: campanha GRUP v1.4, exclusivamente DV.

Cadastro PF reconstruído integralmente a partir das fotografias de referência: 100/100 IDs, 100 documentos distintos com dígitos verificadores matematicamente válidos, 60/60 IDs acima de 180 recuperados. 92 registros ativos e 8 suspensos. Os 10 documentos divergentes da versão anterior foram substituídos nas referências privadas de planejamento, nunca no cadastro operacional.

| Rodada | PF alocados | PF recuperados | PF candidatos | PJ candidatos sem confirmação fotográfica | Casos candidatos com aviso de perfil PF |
|---|---:|---:|---:|---:|---:|
| R01 | 5 | 5 | 5 | 4 | 2 |
| R02 | 89 | 89 | 85 | 58 | 47 |
| R03 | 16 | 16 | 15 | 13 | 10 |
| R04 | 8 | 8 | 8 | 30 | 1 |
| R05 | 33 | 33 | 29 | 25 | 0 |
| R06 | 7 | 7 | 7 | 4 | 3 |
| R07 | 5 | 5 | 4 | 4 | 0 |

As referências de CPF foram preenchidas no Ledger privado nas 206 etapas alocadas; as 31 segregadas continuam sem alocação. Foram verificados os IDs, documentos PF dos componentes e referências PF do preparo em todas as sete rodadas. Nenhuma colisão de IDs por rodada. 64 etapas de 63 casos candidatos requerem revisão do perfil PF de origem em relação ao cenário remapeado, ou conferência de elegibilidade de PF suspensa. Aviso não equivale a falha confirmada nem a alteração de oráculo.

A matriz pública XLSX/CSV preserva os mesmos IDs e não contém CPF/CNPJ ou nomes. O preenchimento cadastral completo deve ocorrer no ambiente autorizado. Os 100 PF foram confrontados com o código fotografado, não com o estado atual do Delta/Backend. PJ ainda possui 29/100 registros recuperados fotograficamente; a confirmação dos restantes é necessária. Também permanecem pendentes disponibilidade dos documentos, preparação física e execução. Nenhum teste funcional foi homologado.
