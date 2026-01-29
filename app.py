import streamlit as st
import google.generativeai as genai

# ==========================================
# 1. APIキーの設定
# ==========================================
# 先ほど成功したキーをそのまま使ってください
import streamlit as st # すでに書いてあるはずですが確認
import google.generativeai as genai

# st.secrets という機能を使って、サーバーの設定画面からキーを読み込みます
genai.configure(api_key=st.secrets["gemini_api_key"])

# 2. モデルの指定（診断で成功したモデル名を固定）
model = genai.GenerativeModel('models/gemini-2.5-flash')

# 3. ページの設定
st.set_page_config(page_title="AIアシスタント", page_icon="🤖")
st.title("🤖 AIチャットアプリ（完成版）")

# 4. チャット履歴の初期化
if "messages" not in st.session_state:
    st.session_state.messages = []

# 5. 過去のメッセージを表示
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 6. ユーザー入力と返答
if prompt := st.chat_input("メッセージを入力..."):
    # ユーザーの入力を表示
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # AIの返答を表示
    with st.chat_message("assistant"):
        with st.spinner("考え中..."):
            try:
                response = model.generate_content(prompt)
                st.markdown(response.text)
                st.session_state.messages.append({"role": "assistant", "content": response.text})
            except Exception as e:
                st.error(f"エラーが発生しました: {e}")