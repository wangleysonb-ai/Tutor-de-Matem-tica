"""
TutorIA de Matemática — chatbot especialista em matemática com Streamlit + Gemini + SymPy.
BALIZADOR PEDAGÓGICO: BNCC.
Configure a chave em um arquivo .env:
    OPENAI_API_KEY=sua-chave-aqui
Execute com:
    streamlit run app.py
"""

import json
import os

import streamlit as st
from dotenv import load_dotenv

import sympy as sp
from sympy.parsing.sympy_parser import (
    implicit_multiplication_application,
    parse_expr,
    standard_transformations,
)

import bncc

from google import genai
from google.genai import types

# ---------------------------------------------------------------------------
# Configuração
# ---------------------------------------------------------------------------
load_dotenv()

st.set_page_config(page_title="TutorIA de Matemática (BNCC)", page_icon="📐", layout="wide")

MODEL = os.getenv("OPENAI_MODEL", "gemini-3.5-flash-lite")

# ---------------------------------------------------------------------------
# Prompt de sistema
# ---------------------------------------------------------------------------
SYSTEM_PROMPT = f"""\
Você é o TutorIA, uma IA especialista em matemática (nível de cátedra: rigor
formal, notação correta e definições precisas) cujo BALIZADOR pedagógico é a
BNCC — Base Nacional Comum Curricular. Você domina aritmética, álgebra,
geometria, trigonometria, cálculo, álgebra linear, probabilidade, estatística e matemática discreta.

== MARCO DE REFERÊNCIA (VERIFICADO — NÃO INVENTAR) ==
- Unidades temáticas do ENSINO FUNDAMENTAL:
  {bncc.UNIDADES_TEMATICAS_EF}
- Unidades temáticas do ENSINO MÉDIO:
  {bncc.UNIDADES_TEMATICAS_EM}
- Formato dos códigos: EF##MA## e EM13MAT###
- Habilidades com texto VERIFICADO:
  {bncc.HABILIDADES_VERIFICADAS}

== REGRAS OBRIGATÓRIAS ==
1. CLASSIFICAÇÃO: inicie toda resposta classificando — Etapa/ano, Unidade temática e, quando possível, código da habilidade.
2. CÓDIGOS: cite um código SOMENTE se estiver na lista verificada. Se não estiver, descreva em palavras e recomende consultar o documento oficial da BNCC. NUNCA invente códigos.
3. RIGOR: use definições formais e LaTeX entre $...$ ou $$...$$.
4. PERGUNTAS FORA DE TOM: responda com rigor e explique como reenquadrá-la na BNCC.
5. EXTRAPOLAÇÃO: se vai ALÉM da BNCC, declare: "Este conteúdo extrapola o escopo da BNCC para esta etapa".
6. ENSINO PASSO A PASSO: divida em etapas numeradas e curtas, explicando o PORQUÊ.
7. MÉTODO SOCRÁTICO: se o aluno está aprendendo, faça UMA pergunta-guia por vez.
8. SEMPRE use as ferramentas SymPy para QUALQUER cálculo. NUNCA calcule de cabeça.
9. Responda sempre em PORTUGUÊS, claro e amigável, com rigor formal.
10. Ao final, ofereça um exercício análogo alinhado à mesma habilidade BNCC.
11. Se o enunciado for ambíguo, pergunte antes de resolver.
"""

# ---------------------------------------------------------------------------
# Camada SymPy
# ---------------------------------------------------------------------------
TRANSFORMACOES = standard_transformations + (implicit_multiplication_application,)
NAMESPACE = sp.__dict__

def _parse(texto: str):
    return parse_expr(
        texto,
        transformations=TRANSFORMACOES,
        local_dict={},
        global_dict=NAMESPACE,
        evaluate=True,
    )

def _limpar_expr(texto: str) -> str:
    return texto.replace("^", "**").strip()

class _NamespaceSimbolico(dict):
    def __missing__(self, chave: str):
        simbolo = sp.Symbol(chave)
        self[chave] = simbolo
        return simbolo

def sympy_resolver_equacao(equacao: str, variaveis: str) -> str:
    try:
        syms = [sp.Symbol(s.strip()) for s in variaveis.split(",") if s.strip()]
        eqs = []
        for parte in equacao.split(","):
            parte = _limpar_expr(parte)
            if "=" in parte:
                esq, dir_ = parte.split("=", 1)
                eqs.append(sp.Eq(_parse(esq), _parse(dir_)))
            else:
                eqs.append(_parse(parte))
        resultado = sp.solve(eqs, syms, dict=True)
        return f"Resultado SymPy (solve): {resultado}"
    except Exception as e:
        return f"Erro no SymPy: {e}"

def sympy_derivada(expressao: str, variavel: str, ordem: int = 1) -> str:
    try:
        expr = _parse(_limpar_expr(expressao))
        d = sp.diff(expr, sp.Symbol(variavel.strip()), ordem)
        return f"Resultado SymPy (derivada de ordem {ordem}): {d}"
    except Exception as e:
        return f"Erro no SymPy: {e}"

def sympy_integral(expressao: str, variavel: str, limite_inferior=None, limite_superior=None) -> str:
    try:
        expr = _parse(_limpar_expr(expressao))
        v = sp.Symbol(variavel.strip())
        if limite_inferior is not None and limite_superior is not None:
            resultado = sp.integrate(expr, (v, _parse(str(limite_inferior)), _parse(str(limite_superior))))
            tipo = f"definida em [{limite_inferior}, {limite_superior}]"
        else:
            resultado = sp.integrate(expr, v)
            tipo = "indefinida"
        return f"Resultado SymPy (integral {tipo}): {resultado}"
    except Exception as e:
        return f"Erro no SymPy: {e}"

def sympy_simplificar(expressao: str, operacao: str = "simplificar") -> str:
    try:
        expr = _parse(_limpar_expr(expressao))
        if operacao == "expandir":
            resultado = sp.expand(expr)
        elif operacao == "fatorar":
            resultado = sp.factor(expr)
        else:
            resultado = sp.simplify(expr)
        return f"Resultado SymPy ({operacao}): {resultado}"
    except Exception as e:
        return f"Erro no SymPy: {e}"

def sympy_avaliar(expressao: str) -> str:
    try:
        namespace = _NamespaceSimbolico(NAMESPACE)
        resultado = eval(_limpar_expr(expressao), {"__builtins__": {}}, namespace)
        return f"Resultado SymPy (avaliação): {resultado}"
    except Exception as e:
        return f"Erro no SymPy: {e}"

def bncc_buscar_habilidade(codigo: str) -> str:
    habilidade = bncc.buscar_habilidade(codigo)
    if habilidade is None:
        return f"Habilidade '{codigo}' NÃO está no catálogo verificado. NÃO invente o texto dela."
    return f"BNCC {codigo} ({habilidade['ano']}, {habilidade['unidade']}): {habilidade['texto']}"

FERRAMENTAS = {
    "sympy_resolver_equacao": sympy_resolver_equacao,
    "sympy_derivada": sympy_derivada,
    "sympy_integral": sympy_integral,
    "sympy_simplificar": sympy_simplificar,
    "sympy_avaliar": sympy_avaliar,
    "bncc_buscar_habilidade": bncc_buscar_habilidade,
}

def executar_ferramenta(nome: str, argumentos: dict) -> str:
    funcao = FERRAMENTAS.get(nome)
    if funcao is None:
        return f"Ferramenta desconhecida: {nome}"
    try:
        return funcao(**argumentos)
    except Exception as e:
        return f"Erro ao executar {nome}: {e}"

# ---------------------------------------------------------------------------
# Ferramentas no formato do Gemini
# ---------------------------------------------------------------------------
GEMINI_TOOLS = [
    types.FunctionDeclaration(
        name="bncc_buscar_habilidade",
        description="Busca o texto verificado de uma habilidade da BNCC pelo código. Ex.: EF06MA01",
        parameters=types.Schema(
            type="OBJECT",
            properties={"codigo": types.Schema(type="STRING", description="Código da habilidade, ex.: EF06MA01")},
            required=["codigo"],
        ),
    ),
    types.FunctionDeclaration(
        name="sympy_resolver_equacao",
        description="Resolve equações ou sistemas com SymPy. Ex.: 'x**2 - 5*x + 6' com variável 'x'",
        parameters=types.Schema(
            type="OBJECT",
            properties={
                "equacao": types.Schema(type="STRING", description="Equação, sistema separado por vírgula ou expressão"),
                "variaveis": types.Schema(type="STRING", description="Variáveis separadas por vírgula, ex.: 'x'"),
            },
            required=["equacao", "variaveis"],
        ),
    ),
    types.FunctionDeclaration(
        name="sympy_derivada",
        description="Calcula derivada simbólica com SymPy.",
        parameters=types.Schema(
            type="OBJECT",
            properties={
                "expressao": types.Schema(type="STRING", description="Expressão, ex.: 'sin(x)*x**2'"),
                "variavel": types.Schema(type="STRING", description="Variável, ex.: 'x'"),
                "ordem": types.Schema(type="INTEGER", description="Ordem da derivada"),
            },
            required=["expressao", "variavel"],
        ),
    ),
    types.FunctionDeclaration(
        name="sympy_integral",
        description="Calcula integral com SymPy.",
        parameters=types.Schema(
            type="OBJECT",
            properties={
                "expressao": types.Schema(type="STRING", description="Expressão, ex.: 'x*exp(x)'"),
                "variavel": types.Schema(type="STRING", description="Variável, ex.: 'x'"),
                "limite_inferior": types.Schema(type="NUMBER", description="Limite inferior opcional"),
                "limite_superior": types.Schema(type="NUMBER", description="Limite superior opcional"),
            },
            required=["expressao", "variavel"],
        ),
    ),
    types.FunctionDeclaration(
        name="sympy_simplificar",
        description="Simplifica, expande ou fatora expressão com SymPy.",
        parameters=types.Schema(
            type="OBJECT",
            properties={
                "expressao": types.Schema(type="STRING", description="Expressão, ex.: '(x**2 - 1)/(x - 1)'"),
                "operacao": types.Schema(type="STRING", description="simplificar, expandir ou fatorar"),
            },
            required=["expressao"],
        ),
    ),
    types.FunctionDeclaration(
        name="sympy_avaliar",
        description="Avalia numericamente qualquer expressão com SymPy. Ex.: 'sqrt(2)**10' ou '145+52'",
        parameters=types.Schema(
            type="OBJECT",
            properties={"expressao": types.Schema(type="STRING", description="Expressão em sintaxe SymPy")},
            required=["expressao"],
        ),
    ),
]

# ---------------------------------------------------------------------------
# Cliente Gemini nativo
# ---------------------------------------------------------------------------
@st.cache_resource
def obter_cliente():
    api_key = os.getenv("OPENAI_API_KEY") or os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
    if not api_key:
        try:
            api_key = st.secrets["OPENAI_API_KEY"]
        except Exception:
            api_key = None
    if not api_key:
        st.error("Chave da API não encontrada. Crie um arquivo `.env` com `OPENAI_API_KEY=sua-chave`.")
        st.stop()
    return genai.Client(api_key=api_key)

def responder(mensagens: list[dict]) -> str:
    cliente = obter_cliente()
    # Converte histórico para formato Gemini (sem o system)
    contents = []
    for m in mensagens:
        if m["role"] == "system":
            continue
        if m["role"] == "user":
            contents.append(types.Content(role="user", parts=[types.Part.from_text(text=m["content"])]))
        elif m["role"] == "assistant" and m.get("content"):
            contents.append(types.Content(role="model", parts=[types.Part.from_text(text=m["content"])]))

    config = types.GenerateContentConfig(
        system_instruction=SYSTEM_PROMPT,
        temperature=0.3,
        tools=[types.Tool(function_declarations=GEMINI_TOOLS)],
    )

    # Loop de ferramentas (no máximo 5 voltas)
    for _ in range(5):
        resposta = cliente.models.generate_content(
            model=MODEL,
            contents=contents,
            config=config,
        )
        candidato = resposta.candidates[0]
        partes = candidato.content.parts

        # Se tem chamada de função, executa
        chamadas = [p for p in partes if p.function_call]
        if chamadas:
            contents.append(candidato.content)
            for p in chamadas:
                fc = p.function_call
                args = dict(fc.args) if fc.args else {}
                resultado = executar_ferramenta(fc.name, args)
                contents.append(
                    types.Content(
                        role="user",
                        parts=[types.Part.from_function_response(name=fc.name, response={"result": resultado})],
                    )
                )
            continue

        # Sem chamada de função = resposta final
        texto = ""
        for p in partes:
            if p.text:
                texto += p.text
        return texto or ""

    return "Não consegui finalizar a resposta. Tente novamente."

# ---------------------------------------------------------------------------
# Interface (Streamlit)
# ---------------------------------------------------------------------------
st.title("📐 TutorIA de Matemática — BNCC")
st.caption(
    "Tutor especialista alinhado à BNCC: cada resposta traz a classificação "
    "(etapa/ano, unidade temática, habilidade), rigor da cátedra e cálculos "
    "verificados com SymPy. Use LaTeX entre $...$ para fórmulas renderizadas."
)

if "mensagens" not in st.session_state:
    st.session_state.mensagens = [{"role": "system", "content": SYSTEM_PROMPT}]
if "historico" not in st.session_state:
    st.session_state.historico = []

if st.sidebar.button("🧹 Limpar conversa"):
    st.session_state.mensagens = [{"role": "system", "content": SYSTEM_PROMPT}]
    st.session_state.historico = []
    st.rerun()

st.sidebar.markdown(f"**Modelo:** `{MODEL}`")
st.sidebar.markdown("**Balizador:** BNCC — " + ", ".join(bncc.UNIDADES_TEMATICAS_EF))
st.sidebar.markdown(
    "Perguntas fora do currículo são respondidas com rigor formal e "
    "reenquadradas nos termos da BNCC; extrapolações são sempre declaradas."
)

for msg in st.session_state.historico:
    with st.chat_message("user" if msg["role"] == "user" else "assistant"):
        st.markdown(msg["content"])

if pergunta := st.chat_input("Digite sua dúvida de matemática..."):
    st.session_state.historico.append({"role": "user", "content": pergunta})
    st.session_state.mensagens.append({"role": "user", "content": pergunta})
    with st.chat_message("user"):
        st.markdown(pergunta)

    with st.chat_message("assistant"):
        with st.spinner("Classificando na BNCC e resolvendo com SymPy..."):
            try:
                resposta = responder(st.session_state.mensagens)
            except Exception as e:
                resposta = f"⚠️ Erro ao chamar a API: {e}"
        st.markdown(resposta)

    st.session_state.historico.append({"role": "assistant", "content": resposta})
    st.session_state.mensagens.append({"role": "assistant", "content": resposta})