import streamlit as st
from auth import login, create_user

try:
    import tampilan as ui
except ImportError:
    import ui

MENU = {
    "admin": {"Pengguna": ":material/group:",
              "Log aktivitas": ":material/history:",
              "Metrik file": ":material/bar_chart:"},
    "user": {"Enkripsi": ":material/lock:",
             "Dekripsi": ":material/lock_open:"},
}

st.set_page_config(page_title="DuoAES", page_icon="🔐",
    layout="centered" if st.session_state.get("user", {}).get("role") == "user" else "wide")
ui.gaya()

if "user" not in st.session_state:
    kiri, kanan = st.columns([1.2, 1], gap="large", vertical_alignment="center")
    with kiri:
        ui.hero()
    with kanan, st.container(key="kartu"):
        tab1, tab2 = st.tabs(["Masuk", "Daftar"])
        with tab1:
            u = st.text_input("Nama pengguna")
            p = st.text_input("Kata sandi", type="password")
            if st.button("Masuk", type="primary", width="stretch"):
                user = login(u, p)
                if user:
                    st.session_state.user = {k: user[k] for k in ("id", "username", "role")}
                    st.rerun()
                st.error("Nama pengguna atau kata sandi salah")
        with tab2:
            nu = st.text_input("Nama pengguna baru")
            np = st.text_input("Kata sandi baru (minimal 8 karakter)", type="password")
            if st.button("Daftar", width="stretch"):
                try:
                    create_user(nu, np)
                    st.success("Akun dibuat, silakan masuk")
                except Exception:
                    st.error("Gagal: nama sudah dipakai atau isian tidak valid")
    st.stop()

user = st.session_state.user
menu = MENU[user["role"]]
if st.session_state.get("menu") not in menu:
    st.session_state.menu = next(iter(menu))


def pilih(nama):
    st.session_state.menu = nama


with st.sidebar:
    st.markdown("## 🔐 DuoAES")
    with st.container(border=True):
        st.markdown(f"**{user['username']}**")
        st.caption("Administrator" if user["role"] == "admin" else "Pengguna")
    for nama, ikon in menu.items():
        st.button(nama, icon=ikon, width="stretch", on_click=pilih, args=(nama,),
                  type="primary" if st.session_state.menu == nama else "tertiary")
    st.divider()
    if st.button("Keluar", icon=":material/logout:", width="stretch"):
        st.session_state.clear()
        st.rerun()

ui.header()
if user["role"] == "admin":
    from views import dasbor
    dasbor.show(user, st.session_state.menu)
elif st.session_state.menu == "Enkripsi":
    from views import encrypt
    encrypt.show(user)
else:
    from views import decrypt
    decrypt.show(user)