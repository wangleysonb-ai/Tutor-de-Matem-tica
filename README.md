# 📐 TutorIA de Matemática — alinhada à BNCC

Tutor de matemática com IA especialista cujo **balizador pedagógico é a BNCC**:
ensina passo a passo, mantém **rigor formal da cátedra matemática** e verifica
**todos os cálculos com SymPy** antes de mostrar o resultado.

## 🚀 Plataforma recomendada para os alunos: Streamlit Community Cloud

**Gratuita, sem instalação e sem cartão de crédito** — o aluno só abre o link
no navegador (celular ou computador).

### Passo a passo para publicar (feito pelo professor — ~10 minutos)

1. **Crie a app em contêiner próprio e coloque o código no GitHub**
   - Crie uma conta gratuita em [github.com](https://github.com) e um
     repositório (pode ser **privado**).
   - Envie os arquivos `app.py`, `bncc.py` e `requirements.txt`
     (**nunca** o `.env` — ele está no `.gitignore` de propósito).

2. **Crie a chave da OpenAI**
   - Em [platform.openai.com](https://platform.openai.com) → API Keys.
   - ⚠️ A chave é **do professor/da escola** e fica escondida como segredo —
     os alunos **nunca** precisam dela nem a veem.

3. **Publique no Streamlit Community Cloud**
   - Acesse [share.streamlit.io](https://share.streamlit.io) e entre com a
     conta do GitHub.
   - Clique em **"Create app"** → *"Paste your GitHub URL"* → informe
     `seu-usuario/seu-repositorio/main/app.py` → **Deploy**.
   - Durante o deploy, o painel mostra os logs; em ~2 minutos a app no ar.

4. **Cadastre a chave como segredo (importante!)**
   - Na página da app: **⋮ (menu) → Settings → Secrets** e adicione:
     ```toml
     OPENAI_API_KEY = "sk-..."      # a chave real vai aqui
     # Opcional, para custos menores:
     # OPENAI_MODEL = "gpt-4o-mini"
     ```
   - Salve e reinicie a app (*Reboot*) se pedire.

5. **Distribua aos alunos**
   - Compartilhe apenas o link da app (`https://seuapp.streamlit.app`).
   - O aluno abre e usa: sem instalar nada, sem chave, sem login.

### Custos e limites
- A hospedagem da Streamlit é **gratuita**; o consumo é da **API da OpenAI**
  (pago por uso pelo professor). Para reduzir custos, use
  `OPENAI_MODEL=gpt-4o-mini` no segredo.

### Alternativas de plataforma
| Plataforma | Como publicar | Observação |
|---|---|---|
| **Streamlit Community Cloud** ✅ | Conecta GitHub → Deploy (acima) | Gratuita, feita para Streamlit |
| Hugging Face Spaces | Crie um Space (SDK Streamlit) e envie os arquivos | Gratuita; chave em *Settings → Variables and secrets* |
| Replit | Importe o repositório e rode `streamlit run app.py` | Gratuita com limites |
| Computador local | Passo a passo abaixo | Sem internet da API, não funciona |

### Rodar no próprio computador (opcional — ex.: sem internet na escola)
```bash
# Requer Python 3.10+ instalado
pip install -r requirements.txt
copy .env.example .env        # Windows  |  no Linux/Mac: cp .env.example .env
# Edite o .env e cole a sua chave da OpenAI
streamlit run app.py
```
O navegador abre em `http://localhost:8501`.

## 🛡️ Proteção de dados (LGPD) e uso por menores

- **Nenhuma conta e nenhum dado pessoal do aluno são coletados pela app.**
  O chat acontece no navegador; o histórico vive apenas na sessão aberta e
  desaparece ao fechar a página (ou ao clicar em 🧹 Limpar conversa).
- **Não digite nas mensagens**: nome completo, CPF, endereço, telefone, fotos
  de pessoas ou qualquer dado que identifique você ou colegas. Envie apenas
  dúvidas de matemática.
- As mensagens são enviadas à **API da OpenAI** para gerar a resposta, sob a
  conta do professor/da escola. Para turmas com menores de idade, isso deve
  estar ciente à coordenação pedagógica e ao responsável legal, conforme a
  política da escola (Lei nº 13.709/2018 — LGPD; art. 14: tratamento de
  crianças exige interesse específico e consentimento do responsável).
- Recomendado: usar a app em atividade orientada pelo professor, com a
  **`st.secrets`** (a chave nunca aparece na tela nem vai para o GitHub).

## 🎓 O que a IA faz
1. **Classifica cada pergunta** na BNCC: etapa/ano, unidade temática e
   habilidade (quando o código está no catálogo verificado).
2. **Rigor de cátedra**: definições formais e notação correta (LaTeX).
3. **Perguntas aleatórias ou mal enunciadas**: respondidas com correção e
   reenquadradas nos termos da BNCC.
4. **Extrapolação declarada**: conteúdo além do escopo da BNCC para a etapa é
   sinalizado explicitamente.
5. **Cálculos verificados com SymPy** (nunca "de cabeça" pelo modelo) e
   exercício análogo ao final.

Unidades temáticas do Ensino Fundamental embutidas: Números, Álgebra,
Geometria, Grandezas e Medidas, Probabilidade e Estatística. Ensino Médio:
Números e Álgebra, Geometria e Medidas, Probabilidade e Estatística,
Combinatória, Matemática Financeira.

## 📁 Estrutura
```
tutor-ia-matematica/
├── app.py            # aplicação (UI + IA + SymPy + alinhamento BNCC)
├── bncc.py           # catálogo verificado da BNCC (unidades, códigos, habilidades)
├── requirements.txt  # dependências (versões testadas)
├── .env.example      # modelo para rodar localmente
├── .gitignore        # evita subir .env/chaves para o GitHub
└── README.md
```

## 📚 Fontes oficiais da BNCC
- Ensino Fundamental: https://basenacionalcomum.mec.gov.br/images/BNCC_EI_EF_110518_versaofinal_site.pdf
- Ensino Médio: https://www.gov.br/mec/pt-br/cne/arquivos/bncc_ensino_medio.pdf
