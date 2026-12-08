import streamlit as st

# unsafe_allow_html=True 속성을 통해 HTML/CSS 적용
st.markdown(
    """
    <style>
    .stButton>button {
        background-color: #4CAF50;
        color: white;
        border-radius: 10px;
        width: 100%;
    }
    </style>
    """,
    unsafe_allow_html=True
)
st.button("커스텀 버튼")

# 1. 페이지 제목
st.title("🚀SKN-34-임형준의 프로필")

# 2. 자기소개
st.write("안녕하세요! ")
st.write("현재 AI 부트캠프에서 Python과 데이터 분석을 공부하고 있습니다.")

# 3. 섹션 나누기
st.divider()

st.header("📋 기본 정보")

# 4. columns 사용
col1, col2 = st.columns(2)

with col1:
    st.write("**이름:** 임형준")
    st.write("**닉네임:** ")

with col2:
    st.write("**관심 분야:** AX, 데이터 분석")
    st.write("**취미:** 여행, 운동, 게임")

st.divider()

st.header("😊 오늘의 상태")

# 5. 입력 위젯 사용
mood = st.selectbox(
    "오늘의 기분을 선택하세요!",
    ["😀 행복", "😎 자신감", "😴 피곤", "🤔 고민 중"]
)

promise = st.text_input("오늘의 한 줄 다짐을 입력하세요!")

# 입력값 출력
st.write(f"오늘의 기분: {mood}")

if promise:
    st.success(f"오늘의 다짐: {promise}")