"""Materialização das três massas auxiliares da campanha DV.

Não escreve, não altera cadastros e não cria solicitações. Consome as listas
fixas existentes e o JSON da rodada. Integração: carregar as três listas
retornadas exclusivamente pelo preparador de mocks autorizado.
"""
from __future__ import annotations
from collections import Counter
from datetime import date, datetime
from decimal import Decimal
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parent
PF_IDS = frozenset(range(101, 300, 2))
PJ_IDS = frozenset(range(62, 261, 2))
TIPOS = {1: "NORMAL", 5: "ISOLADO", 6: "GERENCIAL"}
NATUREZAS = frozenset((
    "Sociedade Anônima Aberta", "Sociedade Anônima Fechada",
    "Sociedade Empresária Limitada", "Sociedade Simples Pura",
    "Sociedade Simples Limitada",
    "Empresa Individual de Responsabilidade Limitada (de Natureza Empresária)",
    "Empresa Individual de Responsabilidade Limitada (de Natureza Simples)",
    "Empresário (Individual)", "Sociedade Unipessoal de Advogados",
    "Empresa Individual Imobiliária", "Produtor Rural (Pessoa Física)",
))
DATA = date(2026, 5, 5)
HORA = datetime(2026, 5, 5, 9, 0, 0)

def exigir(ok, msg):
    if not ok:
        raise ValueError(msg)

def _digito(texto, pesos):
    r = sum(int(v)*p for v,p in zip(texto,pesos)) % 11
    return str(0 if r < 2 else 11-r)

def documento_valido(doc, tipo):
    if not isinstance(doc,str) or not doc.isascii() or not doc.isdigit():
        return False
    if tipo=="PF" and len(doc)==11:
        p1,p2=range(10,1,-1),range(11,1,-1)
    elif tipo=="PJ" and len(doc)==14:
        p1,p2=(5,4,3,2,9,8,7,6,5,4,3,2),(6,5,4,3,2,9,8,7,6,5,4,3,2)
    else:
        return False
    return len(set(doc))>1 and doc[-2:]==_digito(doc[:-2],p1)+_digito(doc[:-1],p2)

def indexar_fixos(pf, pj, resp, referencia=None):
    """Aceita tuplas dos três módulos existentes; dados fixos não são alterados."""
    out={}
    for tipo,rows in (("PF",pf),("PJ",pj)):
        for r in rows:
            exigir(len(r)==(6 if tipo=="PF" else 9),"Contrato cadastral incompatível")
            i,doc=r[:2]
            exigir(type(i) is int and i in (PF_IDS if tipo=="PF" else PJ_IDS)
                   and i not in out,"ID cadastral fora da faixa ou duplicado")
            exigir(documento_valido(doc,tipo),f"Documento inválido no cadastro: ID {i}")
            if tipo=="PF":
                out[i]=dict(id=i,tipo=tipo,doc=doc,nome=r[4],valid=r[3],status=r[5])
            else:
                out[i]=dict(id=i,tipo=tipo,doc=doc,nome=r[4],valid=r[2],
                            mat=str(r[3]) if r[3] is not None else None,
                            nature=r[5],status=r[7])
    exigir(set(i for i in out if i%2)==PF_IDS,"Cadastro PF não corresponde aos 100 IDs")
    exigir(PJ_IDS-{100} <= set(out),"Cadastro PJ não contém os 99 IDs recuperados")
    exigir(len({p["doc"] for p in out.values()})==len(out),"Documento duplicado no cadastro")
    if referencia is not None:
        for i,doc in referencia.items():
            exigir(out[int(i)]["doc"]==doc,f"Documento divergente: ID {i}")
    # Última versão de cada operação; filial é mantida, nunca reescrita.
    # Este índice representa a presença de contrato ativo na fonte fixa.
    # A flag efetivamente derivada pelo Motor é uma validação separada.
    latest={}
    for row in resp:
        exigir(len(row)==10,"Contrato de responsabilidade incompatível")
        estado,versao,raiz,centro,kind,carteira,operacao,filial,ini,fim=row
        exigir(kind in ("F","J"),"Tipo de pessoa de responsabilidade inválido")
        n=9 if kind=="F" else 8
        if isinstance(raiz,str):
            exigir(raiz.isascii() and raiz.isdigit() and len(raiz)==(11 if kind=="F" else 14),
                   "Documento completo de responsabilidade inválido")
            raiz=int(raiz[:n])
        exigir(type(raiz) is int and 0<=raiz<10**n,"Raiz de responsabilidade inválida")
        k=(raiz,kind,centro,carteira,operacao)
        if k in latest and latest[k][1]==versao:
            raise ValueError("Empate de versão de responsabilidade")
        if k not in latest or versao>latest[k][1]:
            latest[k]=(estado,versao,filial,ini,fim)
    active={(k[0],k[1]) for k,v in latest.items() if v[0]!="D" and v[0] is not None}
    for p in out.values():
        k="F" if p["tipo"]=="PF" else "J"
        p["resp"]=(int(p["doc"][:9 if k=="F" else 8]),k) in active
    return out

def ler_rodada(rodada, pasta=ROOT/"dados"/"rodadas"):
    exigir(bool(re.fullmatch(r"[RT]\d{2}\.\d{2}",rodada)),"Rodada inválida")
    plano=json.loads((Path(pasta)/(rodada+".json")).read_text(encoding="utf-8"))
    exigir(plano["rodada"]==rodada and plano["ambiente"]=="DV","Somente DV")
    return plano

def _condicao(p,c):
    if p["tipo"]!=c["tipo"]: return False
    for k in ("valid","status","mat","nature","resp"):
        if k in c and p.get(k)!=c[k]: return False
    if "statusQualquer" in c and p["status"] not in c["statusQualquer"]: return False
    if "natureAllowed" in c and ((p.get("nature") in NATUREZAS)!=c["natureAllowed"]):
        return False
    return not(c.get("ausente") or c.get("respEspecial"))

def validar_plano(plano, cad):
    exigir(plano["ambiente"]=="DV" and plano["rota"]=="E2E_DV",
           "Trilha de ensaio isolado não pode preparar massa de submissão")
    docs=set(); donos={}; ids_solicitados=[]
    exigir(len(plano["casos"])==plano["quantidade_casos"],"Quantidade de casos divergente")
    exigir(sum(len(c["passos"]) for c in plano["casos"])==plano["quantidade_etapas"],
           "Quantidade de etapas divergente")
    for c in plano["casos"]:
        for i in c["identidades_reservadas"]:
            exigir(i in cad and i not in donos,f"Identidade de suporte repetida: {i}")
            donos[i]=c["cenario"]
        for cond in c["condicoes_dados_fixos"]:
            i=cond["id"]
            exigir(donos.get(i)==c["cenario"] and _condicao(cad[i],cond),
                   f"Condição fixa divergente: caso {c['cenario']}, ID {i}")
        for n,p in enumerate(c["passos"],1):
            exigir(p["passo"]==n,"Sequência fora de ordem")
            for i in p["componentes"]:
                exigir(donos.get(i)==c["cenario"],"Componente fora da reserva")
                d=cad[i]["doc"]
                exigir(d not in docs,f"Documento reutilizado: caso {c['cenario']}, ID {i}")
                docs.add(d);ids_solicitados.append(i)
    exigir(set(donos)==set(plano["identidades_reservadas"]),"Reserva divergente")
    exigir(len(docs)==plano["quantidade_documentos_submissao"],"Contagem documental divergente")
    massa=plano["massa_auxiliar"]
    grupos={g["id"] for g in massa["grupos"]}
    exigir(len(grupos)==len(massa["grupos"]),"Grupo duplicado")
    exigir(all(g["tipo"] in TIPOS for g in massa["grupos"]),"Tipo de grupo não homologado")
    for c in massa["componentes"]:
        exigir(c["grupo"] in grupos and c["id"] in donos,"Componente órfão")
    for q in massa["qsa"]:
        exigir(q["titular"] in donos and q["socio"] in donos and cad[q["titular"]]["tipo"]=="PJ",
               "QSA órfão ou titular não PJ")
        exigir(donos[q["titular"]]==donos[q["socio"]],"QSA cruza casos")
    exigir(len({(c["grupo"],cad[c["id"]]["doc"]) for c in massa["componentes"]})==len(massa["componentes"]),
           "Chave de componente duplicada")
    exigir(len({(cad[q["titular"]]["doc"],cad[q["socio"]]["doc"]) for q in massa["qsa"]})==len(massa["qsa"]),
           "Chave de QSA duplicada")
    # Uma mesma identidade em mais de um GE é admitida somente se o cenário
    # explicitamente testa sobreposição. Não equivale a duas solicitações.
    mult=Counter(x["id"] for x in massa["componentes"])
    exigir(all(donos[i] in ("U19","P12") for i,n in mult.items() if n>1),
           "Sobreposição de componente fora do ensaio previsto")
    return ids_solicitados

def _qsa(q,cad):
    t,s=cad[q["titular"]],cad[q["socio"]]
    v=Decimal(str(q["percentual"]))
    exigir(v.is_finite() and v==v.quantize(Decimal("0.01")) and abs(v)<1000,
           "Percentual fora do contrato decimal(5,2)")
    return (t["doc"],v,1,s["nome"],date(1001,10,1),s["id"],s["doc"],DATA)

def materializar_rodada(rodada, dados_pessoa_fis, dados_pessoa_jurid,
                       dados_oper_resp, *, referencia=None, pasta=ROOT/"dados"/"rodadas"):
    """Retorna somente três listas físicas de tuplas, sem acesso de escrita."""
    plano=ler_rodada(rodada,pasta)
    cad=indexar_fixos(dados_pessoa_fis,dados_pessoa_jurid,dados_oper_resp,referencia)
    ids=validar_plano(plano,cad)
    m=plano["massa_auxiliar"]
    grupos=[(g["id"],g["tipo"],g["nome"],TIPOS[g["tipo"]],DATA,DATA,HORA,
             "MOCK_DV",HORA) for g in m["grupos"]]
    componentes=[(x["grupo"],cad[x["id"]]["doc"],cad[x["id"]]["nome"],
                  "F" if cad[x["id"]]["tipo"]=="PF" else "J",
                  "N",DATA,DATA,DATA,"MOCK_DV",1,"Padrão",HORA)
                 for x in m["componentes"]]
    qsa=[_qsa(q,cad) for q in m["qsa"]]
    return {"DADOS_GRUPOS_ATIVOS":grupos,"DADOS_COMPONENTES_ATIVOS":componentes,
            "DADOS_QSA":qsa,
            "solicitacoes":[{"etapa":p["etapa"],"acao":p["acao"],
                             "grupo":p["grupo"],"tipo_grupo":p["tipo_grupo"],
                             "grupos_secundarios":p["grupos_secundarios"],
                             "grupo_dinamico":p["grupo_dinamico"],
                             "documentos":[cad[i]["doc"] for i in p["componentes"]],
                             "esperado_motor":p["esperado_motor"]}
                            for c in plano["casos"] for p in c["passos"]],
            "rodada":rodada,"quantidade_documentos":len(ids),
            "estado":"PREVIEW_SEM_ESCRITA"}

def preparar_intermediario(plano, etapa, cad, evidencia_anterior):
    """Calcula somente substituições de QSA, sem restaurar grupos/componentes."""
    exigir(plano["ambiente"]=="DV" and plano["rota"]=="E2E_DV","Somente DV")
    exigir(bool(str(evidencia_anterior or "").strip()),"Evidência anterior obrigatória")
    p=next((p for c in plano["casos"] for p in c["passos"] if p["etapa"]==etapa),None)
    exigir(p is not None and p["passo"]>1,"Não é etapa intermediária")
    q=p["preparo_intermediario"]["qsa_substituir"]
    rows=[_qsa({"titular":x["titular"],"socio":s["id"],"percentual":s["percentual"]},cad)
          for x in q for s in x["socios"]]
    exigir(len({(r[0],r[6]) for r in rows})==len(rows),"QSA intermediário duplicado")
    return {"titulares_substituir":[cad[x["titular"]]["doc"] for x in q],
            "DADOS_QSA":rows,"preservar_grupos_e_componentes":True,
            "resolver_ge_dinamico":p["preparo_intermediario"]["resolver_ge_dinamico"]}
