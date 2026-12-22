import streamlit as st
import mysql.connector

try:
    conn = mysql.connector.connect(**st.secrets["mysql"])
    cur = conn.cursor()
    cur.execute("SHOW TABLES")
    st.success("Koneksi database berhasil")
    st.write([row[0] for row in cur.fetchall()])
    conn.close()
except Exception as e:
    st.error(f"Gagal: {e}")
