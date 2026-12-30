import streamlit as st
from auth import login, create_user

st.set_page_config(page_title="DuoAES", page_icon="🔐")
st.title("🔐 Pengamanan Dokumen AES-256")

if "user" not in st.session_state:
    st.caption("Masuk untuk mengenkripsi dan mendekripsi dokumen Anda.")
    tab1, tab2 = st.tabs(["Masuk", "Daftar"])
    with tab1:
        u = st.text_input("Nama pengguna")
        p = st.text_input("Kata sandi", type="password")
        if st.button("Masuk", type="primary"):
            user = login(u, p)
            if user:
                st.session_state.user = {k: user[k] for k in ("id", "username", "role")}
                st.rerun()
            st.error("Nama pengguna atau kata sandi salah")
    with tab2:
        nu = st.text_input("Nama pengguna baru")
        np = st.text_input("Kata sandi baru (minimal 8 karakter)", type="password")
        if st.button("Daftar"):
            try:
                create_user(nu, np)
                st.success("Akun dibuat, silakan masuk")
            except Exception:
                st.error("Gagal: nama sudah dipakai atau isian tidak valid")
    st.stop()

user = st.session_state.user
st.sidebar.write(f"**{user['username']}** ({user['role']})")
if st.sidebar.button("Keluar"):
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
