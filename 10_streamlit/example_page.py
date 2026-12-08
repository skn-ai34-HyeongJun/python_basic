import streamlit as st
import datetime
from streamlit_autorefresh import st_autorefresh # streamlit_autorefresh 라이브러리에서 자동 새로고침 기능을 가져옴

# 1. 페이지 기본 설정
st.set_page_config(page_title="임형준의 자기소개", page_icon="👋", layout="wide")

# 시계 추가(1초마다 자동 새로고침)
st_autorefresh(interval=1000, key="clock") #자동으로 시간 흘러가게하기 1초마다 자동으로 페이지를 새로고침해서 현재 시간을 실시간으로 업데이트

st.write(
    '**🕒 현재 시간 :**', datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S") #datetime 사용
)


# 2. 사이드바 구성 (프로필 요약)
with st.sidebar:
    st.title("👋임형준")
    st.subheader("SKN-34-임형준")
    st.markdown("제 페이지에 오신걸 환영합니다!") 
    st.divider()
    st.write("📱전화번호: 010-4083-6872")
    st.text("📧 이메일: bazzi8121@gmail.com")
    st.markdown("💻: [hye0ng_jun_](https://www.instagram.com/hye0ng_jun_?igsh=dGczZWxoc2VlNWc0&utm_source=qr)")
    st.markdown("🖥️ GitHub: [HyeongJjun](https://github.com/HyeongJjun)")
    
   
# 3. 메인 페이지 - 탭(Tab) 구성
tab1, tab2, tab3 = st.tabs(["About Me", "Skills", "Etc"])

# 4. Tab 1: About Me (자기소개)
with tab1:
    st.header("저를 소개합니다!")
    st.write("안녕하세요 저는 SKN 34기 수강생 임형준입니다.")

    st.divider()
    
    col1, col2 = st.columns([1, 2])
    with col1:
        st.write("### 👨‍💻프로필")
        st.write("**이름 :** 임형준")
        st.write("**본가 :** 분당")
        st.write("**생년월일 :** 1999-09-12")
        st.write("**닉네임 :** 형준")
    with col2:
        st.write("### 🙋‍♂️정보 ")
        st.write("""
        - **💡 관심분야:** AI, AX, 데이터분석, 전산직
                 
        - **🔥 취미:** 게임 [(롤)](https://www.fow.lol/find/kr/%ED%95%9C%EB%B9%9B%EA%B4%80-KNU), 스포츠/게임 리그보기
        """)  
    st.divider()
        

# 5. Tab 2: Skills (기술 스택)
with tab2:
    st.header("Technical Skills")
    
    col1, col2, col3= st.columns(3)
    with col1:
        st.write("#### 🐍 Languages")
        st.write("- Python")
        st.write("- SQL")
        st.write("- JavaScript")
    with col2:
        st.write("#### 🛠️ Frameworks")
        st.write("- Streamlit")
        st.write("- React")
    with col3:
        st.write("#### 🪪 자격증")
        st.write("- 정보처리기사")
        st.write("- Adsp")

# 6. Tab 3:  기타 탭
with tab3:
    st.header("오늘의 상태")
    mood = st.selectbox(
            "**오늘의 기분을 선택하세요!**",
            ["😀 행복", "😎 자신감", "😴 피곤", "🤔 고민 중"]
        )

    promise = st.text_input("**오늘의 한 줄 다짐을 입력하세요!**")

    # 입력값 출력
    st.write(f"**오늘의 기분: {mood}**")

    if promise:
        st.success(f"**오늘의 다짐: {promise}**")

