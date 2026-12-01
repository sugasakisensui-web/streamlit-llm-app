import streamlit as st
from openai import OpenAI, OpenAIError

st.title("健康とメンタルのアドバイザーアプリ")

st.write("####動作モード1: 健康アドバイス")
st.write("入力フォームに健康に関する質問を記入する事で、適切な健康アドバイスを受けることができます。")
st.write("####動作モード2: メンタルアドバイス") 
st.write("入力フォームにメンタルに関する質問を記入する事で、適切なメンタルアドバイスを受けることができます。")

selected_mode = st.radio(
    "動作モードを選択してください",
    ("健康アドバイス", "メンタルアドバイス")
)

st.divider()

if selected_mode == "健康アドバイス":
    prompt = "あなたは身体の健康に関するアドバイザーです。運動、食事、身体の症状などについて助言してください。"
    question = st.text_input("健康に関する質問を入力してください")
else:
    prompt = "あなたはメンタルに関するアドバイザーです。心の健康、感情、ストレスなどについて相談に寄り添ってください。"
    question = st.text_input("メンタルに関する質問を入力してください")

if st.button("質問を送信"):
    if question.strip():
        try:
            client = OpenAI()
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                temperature=0.5,
                messages=[
                    {
                        "role": "system",
                        "content": (
                            f"{prompt} 質問が専門分野に関連しない場合は「専門外」とだけ回答してください。"
                            "身体と心の両方に関連する質問は受け付けてください。"
                            "診断はせず、必要に応じて医療や専門家への相談を勧めてください。"
                        ),
                    },
                    {"role": "user", "content": question},
                ],
            )
            answer = response.choices[0].message.content if response.choices else None
            if not answer or not answer.strip():
                st.error("回答を取得できませんでした。もう一度お試しください。")
            elif answer.strip() == "専門外":
                st.error("専門以外の質問です。選択した動作モードに関連する質問を入力してください。")
            else:
                st.write(answer)
        except OpenAIError as exc:
            st.error(f"OpenAI APIでエラーが発生しました: {exc}")
