# DeepSeek-R1 챗봇

LangChain + Streamlit + Ollama로 만든 **로컬 AI 챗봇**입니다.
OpenAI API를 쓰지 않고, DeepSeek-R1 모델을 내 컴퓨터에서 직접(로컬) 실행합니다.

## 주요 기능
- **로컬 LLM**: Ollama로 DeepSeek-R1(`deepseek-r1:1.5b`)을 로컬 실행 (외부 API 미사용)
- **멀티턴 대화**: 이전 대화를 기억하고 이어서 응답
- **LangChain**: 대화 메시지 관리 및 모델 연동
- **Streamlit**: 웹 채팅 UI

## 실행 방법

### 1. Ollama로 모델 준비 (Docker 사용)
```bash
docker run -d -v ollama:/root/.ollama -p 11434:11434 --name ollama ollama/ollama
docker exec -it ollama ollama pull deepseek-r1:1.5b
```

### 2. 파이썬 패키지 설치
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### 3. 앱 실행
```bash
streamlit run app.py
```
브라우저에서 `http://localhost:8501` 로 접속하여 채팅합니다.

## 기술 스택
- Python
- LangChain (`langchain-ollama`)
- Streamlit
- Ollama (DeepSeek-R1)
