# Materialização e execução — DV

## Dados fixos e massas auxiliares
Os módulos PF, PJ e responsabilidade existentes são somente leitura. A preparação física consiste exclusivamente nas três listas de grupos, componentes e QSA. Não criar nem alterar documentos ou contratos. As condições cadastrais dos casos são filtros de escolha, nunca comandos de UPDATE.

Exemplo de preparação em notebook ou task:

```python
from materializar_rodada import materializar_rodada
from dados_pessoa_fis import DADOS_PESSOA_FIS
from dados_pessoa_jurid import DADOS_PESSOA_JURID
from dados_oper_resp import DADOS_OPER_RESP

massa = materializar_rodada(
    "R01.01",
    DADOS_PESSOA_FIS,
    DADOS_PESSOA_JURID,
    DADOS_OPER_RESP,
)
dados_qsa = massa["DADOS_QSA"]
dados_grupos = massa["DADOS_GRUPOS_ATIVOS"]
dados_componentes = massa["DADOS_COMPONENTES_ATIVOS"]
```

Conectar essas três listas às classes concretas existentes e ao carregamento autorizado de DV. Não usar o preparador anterior: ele aplicava alterações cadastrais e de responsabilidade que não são permitidas nesta revisão. O materializador não escreve nas tabelas e não submete solicitações. A preparação de cada rodada substitui somente o conjunto auxiliar anterior, após comprovar que o destino é sintético, exclusivo, ocioso e que há cópia de recuperação. É proibido substituir tabelas fixas. Não executar o conjunto auxiliar técnico como massa operacional.

## Aceite antes de cada rodada
1. Verificar os três módulos fixos contra o estado efetivo de DV; o ID PJ 100 não foi localizado no arquivo fornecido. Não criar esse registro.
2. Confirmar disponibilidade de todos os documentos reservados para submissão, incluindo pedidos anteriores. A liberação entre rodadas deve ser confirmada pelo Backend.
3. Validar a compatibilidade dos schemas das três listas. As datas de inclusão/atualização, categoria 1 e indicador N são defaults sintéticos de preparação, não regras de negócio.
4. Confirmar roteamento exclusivo DV e comportamento de geração do código de grupo novo. Ajustar os pontos de integração antes de qualquer escrita.
5. Conferir a flag derivada de responsabilidade na preparação vigente: o filtro recuperado usa filial 1 e as operações fixas possuem filial 0. Não editar a fonte para forçar resultado. Casos que dependem dessa flag não podem ser homologados enquanto houver divergência.
6. Confirmar o oráculo, estado inicial e a massa auxiliar de cada caso; verificar o grupo e os vínculos também nos sistemas consumidores.

## Durante a rodada
Registrar cada solicitação uma única vez. Uma rodada tem uma massa inicial conjunta, com papéis exclusivos entre casos. Processar em sequência quando houver dependência e capturar resultado e efeitos antes do próximo passo. O materializador de etapa intermediária retorna apenas os titulares e as linhas de QSA a substituir; não restaurar a massa, nem alterar os dados fixos. Resolver o código de grupo gerado no passo anterior quando previsto. Reprocessamento testa a mesma chave, sem novo pedido.

## Trilha de ensaio isolado
Os conjuntos T contêm o modelo lógico, os componentes simulados e as condições pretendidas. Executar em DataFrames de teste isolados (ou ensaio de barreira de interface sem criar pedido). Condições cadastrais/contratuais ausentes podem ser simuladas somente em cópias transitórias, nunca em tabelas fixas. Não enviar as listas simuladas ao Backend. Os oráculos de NULL, ausência, deduplicação, concorrência, histórico e eventos requerem revisão e evidência; a presença de um modelo não prova execução.

## Resultado
PASS/FAIL exige comparação de decisões e efeitos de persistência/eventos; caso bloqueado deve ser registrado com motivo. Nenhuma execução funcional foi realizada nesta preparação. As tasks de escrita precisam ser integradas às classes existentes e validadas no ambiente autorizado.
