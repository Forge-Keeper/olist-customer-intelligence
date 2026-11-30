# Comunicação para a equipe

Pessoal, atualizamos o planejamento dos testes integrados do Motor GRUP para a v1.4, exclusivamente DV. Identificamos que a restrição do Backend impede reutilizar CPF/CNPJ em solicitações distintas, mesmo após restaurar as massas. Reorganizamos a alocação por rodada, mantendo os 100 PF e 100 PJ existentes e sem alterar documentos cadastrais.

O pacote reúne plano, roteiro, matriz e controle de evidências. São 217 casos e 237 etapas: 190 candidatas, 16 bloqueadas e 31 segregadas. Antes da execução, precisamos conciliar os documentos existentes, confirmar a disponibilidade no Backend e validar a preparação física e os oráculos. A R02 reserva 89 PF e 89 PJ, incluindo casos ainda bloqueados. Não executar o job antigo com os JSONs revisados.

Peço às equipes de Backend e Frontend que confirmem o procedimento de reserva/liberação entre rodadas e a lista de documentos indisponíveis. Dados/QA fecharão o preparo e o aceite. Os resultados esperados são referências de teste, não resultados homologados.
