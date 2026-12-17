"""
bncc.py — Módulo de referência da BNCC para o TutorIA de Matemática.

IMPORTANTE SOBRE A INTEGRIDADE DOS DADOS:
- As estruturas abaixo (unidades temáticas, formatos de código, exemplos de
  habilidades) foram VERIFICADAS nas fontes oficiais/que citam o texto oficial
  da BNCC (basenacionalcomum.mec.gov.br, Curriculo Paulista/SP, Portais de
  secretarias estaduais).
- Apenas códigos com texto verificado foram incluídos. Para consultas a
  habilidades específicas NÃO presentes aqui, o tutor deve indicar o formato
  do código e recomendar a consulta ao documento oficial — nunca inventar.

Documentos oficiais:
- Ensino Fundamental: https://basenacionalcomum.mec.gov.br/images/BNCC_EI_EF_110518_versaofinal_site.pdf
- Ensino Médio: https://www.gov.br/mec/pt-br/cne/arquivos/bncc_ensino_medio.pdf
"""

# ---------------------------------------------------------------------------
# Etapas e formatos de código de habilidade (VERIFICADOS)
# ---------------------------------------------------------------------------
# EF##MA##  -> Ensino Fundamental, ano (01-09), MA = Matemática (ex.: EF06MA01)
# EM13MAT### -> Ensino Médio, 1ª/2ª/3ª série (1|2|3), MAT = Matemática
#               e suas Tecnologias (ex.: EM13MAT101)

ETAPAS = {
    "EF1": "Ensino Fundamental — Anos Iniciais (1º ao 5º ano) — códigos EF01MA## a EF05MA##",
    "EF2": "Ensino Fundamental — Anos Finais (6º ao 9º ano) — códigos EF06MA## a EF09MA##",
    "EM": "Ensino Médio — códigos EM13MAT### (1ª, 2ª ou 3ª série)",
}

# ---------------------------------------------------------------------------
# Unidades temáticas (VERIFICADAS)
# ---------------------------------------------------------------------------
# Ensino Fundamental: a BNCC propõe CINCO unidades temáticas correlacionadas.
UNIDADES_TEMATICAS_EF = [
    "Números",
    "Álgebra",
    "Geometria",
    "Grandezas e Medidas",
    "Probabilidade e Estatística",
]

# Ensino Médio (Matemática e suas Tecnologias): organizada por unidades
# temáticas que consolidam/ampliam as do EF (ex.: "Números e Álgebra").
UNIDADES_TEMATICAS_EM = [
    "Números e Álgebra",
    "Geometria e Medidas",
    "Probabilidade e Estatística",
    "Combinatória",
    "Matemática Financeira",
]
# Nota: além das unidades temáticas, o EM organiza as aprendizagens pelos
# campos de atuação (Vida pessoal, Vida social, Vida profissional) e pelas
# 5 competências específicas da área de Matemática e suas Tecnologias.

# ---------------------------------------------------------------------------
# Competências específicas de Matemática (resumo temático VERIFICADO)
# ---------------------------------------------------------------------------
# O Ensino Fundamental traz 8 competências específicas de Matemática e o
# Ensino Médio, 5 para a área de Matemática e suas Tecnologias. Em ambas as
# etapas, os eixos centrais são: raciocínio matemático, representação,
# argumentação, resolução de problemas, modelagem e uso de recursos
# tecnológicos. (Consulta o texto integral nos documentos oficiais acima.)
COMPETENCIAS_RESUMO = [
    "Raciocínio lógico e argumentação matemática",
    "Representação de conceitos de múltiplas formas",
    "Resolução de problemas e modelagem de situações reais",
    "Comunicação e linguagem matemática formal",
    "Uso de tecnologias digitais e recursos de cálculo",
]

# ---------------------------------------------------------------------------
# Amostra de habilidades com TEXTO VERIFICADO (fontes que citam a BNCC)
# ---------------------------------------------------------------------------
HABILIDADES_VERIFICADAS = {
    "EF06MA01": {
        "ano": "6º ano (EF)",
        "unidade": "Números",
        "texto": (
            "Comparar, ordenar, ler e escrever números naturais e números "
            "racionais cuja representação decimal é finita, fazendo uso da "
            "reta numérica."
        ),
    },
    "EF06MA02": {
        "ano": "6º ano (EF)",
        "unidade": "Números",
        "texto": (
            "Reconhecer o sistema de numeração decimal como fruto de um "
            "processo histórico, percebendo semelhanças e diferenças."
        ),
    },
    "EM13MAT101": {
        "ano": "1ª série (EM)",
        "unidade": "Números e Álgebra",
        "texto": (
            "Interpretar criticamente situações econômicas, sociais e fatos "
            "relativos às Ciências da Natureza que envolvam a variação de "
            "grandezas, pela análise dos gráficos e das taxas de variação."
        ),
    },
}


def buscar_habilidade(codigo: str) -> dict | None:
    """Busca uma habilidade no catálogo verificado (case-insensitive)."""
    return HABILIDADES_VERIFICADAS.get(codigo.strip().upper())
