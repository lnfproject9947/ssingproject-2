import re
import streamlit as st
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

# ── 페이지 설정 ──
st.set_page_config(page_title="DeepSeek 챗봇", page_icon="🤖")
st.title("🤖 DeepSeek-R1 챗봇")

# ── 로컬 LLM 연결 (Ollama로 돌리는 DeepSeek 모델) ──
llm = ChatOllama(model="deepseek-r1:1.5b")

# ── DeepSeek-R1의 <think> 추론 부분 숨기기 (최종 답변만 표시) ──
def strip_think(text):
    return re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL).strip()

# ── 대화 기록 초기화 (멀티턴의 핵심: 이 리스트에 대화가 계속 쌓임) ──
if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(content="당신은 반드시 한국어로만 답하는 AI 어시스턴트입니다. 어떤 경우에도 중국어나 영어를 쓰지 마세요. You MUST respond only in Korean.")
    ]

# ── 지금까지의 대화를 화면에 다시 그려줌 ──
for msg in st.session_state.messages:
    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.markdown(msg.content)
    elif isinstance(msg, AIMessage):
        with st.chat_message("assistant"):
            st.markdown(msg.content)
    # SystemMessage(역할 설정)는 화면에 안 보여줌

# ── 사용자가 입력하면 ──
if prompt := st.chat_input("메시지를 입력하세요"):
    # 1) 사용자 메시지를 기록에 추가 + 화면에 표시
    st.session_state.messages.append(HumanMessage(content=prompt))
    with st.chat_message("user"):
        st.markdown(prompt)

    # 2) 지금까지의 '전체 대화'를 모델에 넘겨서 답변 생성 (= 맥락 기억)
    with st.chat_message("assistant"):
        with st.spinner("생각 중..."):
            response = llm.invoke(st.session_state.messages)
        answer = strip_think(response.content)
        st.markdown(answer)

    # 3) AI 답변도 기록에 추가 (다음 턴에서 이 대화를 기억하게 됨)
    st.session_state.messages.append(AIMessage(content=answer))
