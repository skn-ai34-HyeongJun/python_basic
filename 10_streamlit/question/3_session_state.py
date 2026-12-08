import streamlit as st

st.title("Counter")

# 처음 실행될 때만 생성
if "customer_count" not in st.session_state:
    st.session_state.customer_count = 0

# 손님 추가
if st.button("손님 한 명 추가요~!"):
    st.session_state.customer_count += 1

# 초기화
if st.button("오늘 장사 끝! 손님 수 초기화할게요~"):
    st.session_state.customer_count = 0
 
# 출력
st.write(f"지금까지 온 손님 수: {st.session_state.customer_count}")