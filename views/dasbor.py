import bcrypt
import streamlit as st
from auth import create_user
from db import query


def show(user):
    st.header("Dasbor Admin")
    tab1, tab2, tab3 = st.tabs(["Pengguna", "Log aktivitas", "Metrik file"])
    with tab1:
        users = query("SELECT id, username, role, created_at FROM users", fetch=True)
        st.dataframe(users)

        st.subheader("Tambah pengguna")
        u = st.text_input("Nama pengguna")
        p = st.text_input("Kata sandi", type="password")
        if st.button("Tambah"):
            try:
                create_user(u, p)
                st.rerun()
            except Exception:
                st.error("Gagal menambah pengguna")

        st.subheader("Ubah atau hapus pengguna")
        t = st.selectbox("Pilih pengguna", users, format_func=lambda x: x["username"])
        nama = st.text_input("Nama baru", value=t["username"], key=f"nama{t['id']}")
        sandi = st.text_input("Kata sandi baru (kosongkan jika tetap)",
                              type="password", key=f"sandi{t['id']}")
        if st.button("Simpan perubahan"):
            if not nama or (sandi and not 8 <= len(sandi.encode()) <= 72):
                st.error("Nama wajib diisi, kata sandi 8 sampai 72 byte")
            else:
                try:
                    query("UPDATE users SET username=%s WHERE id=%s", (nama, t["id"]))
                    if sandi:
                        h = bcrypt.hashpw(sandi.encode(), bcrypt.gensalt()).decode()
                        query("UPDATE users SET password_hash=%s WHERE id=%s", (h, t["id"]))
                    st.success("Perubahan disimpan")
                except Exception:
                    st.error("Gagal: nama sudah dipakai atau tidak valid")

        yakin = st.checkbox("Saya yakin ingin menghapus", key=f"hapus{t['id']}")
        if st.button("Hapus pengguna", disabled=not yakin):
            files = query("SELECT COUNT(*) AS n FROM files WHERE owner_id=%s",
                          (t["id"],), fetch=True)
            if t["id"] == user["id"]:
                st.error("Tidak bisa menghapus akun sendiri")
            elif files[0]["n"] > 0:
                st.error("Pengguna masih memiliki file")
            else:
                query("UPDATE activity_logs SET user_id=NULL WHERE user_id=%s", (t["id"],))
                query("DELETE FROM users WHERE id=%s", (t["id"],))
                st.rerun()
    with tab2:
        st.dataframe(query("SELECT * FROM activity_logs ORDER BY id DESC", fetch=True))
    with tab3:
        st.dataframe(query("SELECT original_name, original_size, encrypted_size, "
                           "encrypt_ms FROM files", fetch=True))
