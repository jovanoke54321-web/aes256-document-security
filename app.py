import streamlit as st
from auth import login, create_user

st.title("Pengamanan Dokumen AES-256")

if "user" not in st.session_state:
    tab1, tab2 = st.tabs(["Login", "Daftar"])
    with tab1:
        u = st.text_input("Username")
        p = st.text_input("Password", type="password")
        if st.button("Login"):
            user = login(u, p)
            if user:
                st.session_state.user = {k: user[k] for k in ("id", "username", "role")}
                st.rerun()
            st.error("Username atau password salah")
    with tab2:
        nu = st.text_input("Username baru")
        np = st.text_input("Password baru", type="password")
        if st.button("Daftar"):
            try:
                create_user(nu, np)
                st.success("Akun dibuat, silakan login")
            except Exception:
                st.error("Gagal: username sudah dipakai atau isian tidak valid")
    st.stop()

user = st.session_state.user
st.sidebar.write(f"{user['username']} ({user['role']})")
if st.sidebar.button("Logout"):
    st.session_state.clear()
    st.rerun()

if user["role"] == "admin":
    from views import admin
    admin.show(user)
elif st.sidebar.radio("Menu", ["Enkripsi", "Dekripsi"]) == "Enkripsi":
    from views import encrypt
    encrypt.show(user)
else:
    from views import decrypt
    decrypt.show(user)