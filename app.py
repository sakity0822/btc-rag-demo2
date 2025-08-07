
import streamlit as st
from rag_chain import get_rag_response

st.set_page_config(page_title="胆道がん RAG支援チャット", layout="wide")

st.title("💬 胆道がん 三次治療以降 RAG支援チャット")
st.write("PubMed論文に基づいて、三次治療以降の選択肢をAIが提示します。")

# ▼選択式UI
stage = st.selectbox("治療ステージを選択：", ["3次治療", "4次治療", "その他レアケース"])
user_input = st.text_input("症状や条件を入力してください（例：肝転移がある場合）")

if user_input:
    with st.spinner("AIがPubMed論文から検索・回答中..."):
        answer, reliability, references = get_rag_response(user_input, stage)

    st.subheader("🔎 回答（AI）")
    st.write(answer)

    st.subheader("📊 信頼性レベル")
    st.write(reliability)

    st.subheader("📚 参考文献")
    for ref in references:
        st.markdown(f"- {ref}")
