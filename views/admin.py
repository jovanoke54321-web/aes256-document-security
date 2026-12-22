import streamlit as st
from auth import create_user
from db import query


def show(user):
    st.header("Dashboard Admin")
    st.subheader("Pengguna")
    st.dataframe(query("SELECT id, username, role, created_at FROM users", fetch=True))
    u = st.text_input("Username user baru")
    p = st.text_input("Password", type="password")
    if st.button("Tambah user"):
        try:
            create_user(u, p)
            st.rerun()
        except Exception:
            st.error("Gagal menambah user")
    st.subheader("Log aktivitas")
    st.dataframe(query("SELECT * FROM activity_logs ORDER BY id DESC", fetch=True))
    st.subheader("Metrik file")
    st.dataframe(query("SELECT original_name, original_size, encrypted_size, encrypt_ms "
                       "FROM files", fetch=True))
