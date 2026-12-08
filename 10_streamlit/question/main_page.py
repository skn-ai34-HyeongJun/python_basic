import streamlit as st

st.title("오늘은 수요일")

st.divider()

st.header('오늘은 Streamlit 배우는 날🔥🔥🔥')
st.subheader('Streamlit으로 나만의 데모 페이지 만들기~~~!')

st.divider()

# 텍스트 입력 위젯 생성
site = st.text_input("오늘 내가 만들어보고 싶은 사이트는?!", value="")
st.write(site)

# 외부 링크로 연결되는 버튼 생성
link = st.text_input("", value = "")
st.link_button(f"{link} 접속하기", url=link)

if st.button(f"{link} 접속하기 :") :
    st.success(f"{link} 접속 중!!!!🚀🚀🚀🚀")
