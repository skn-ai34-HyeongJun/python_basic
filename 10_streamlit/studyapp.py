import pandas as pd
import pymysql
import streamlit as st

st.title("메뉴 조회")

conn = pymysql.connect(
    host="localhost",
    port=3306,
    user="root",
    password="1234",
    database="menudb",
    charset="utf8mb4",
) # 디비 연결

df = pd.read_sql("SELECT * FROM tbl_menu", conn) # sql 쿼리 실행
conn.close() # 디비 연결 종료

st.dataframe(df) 