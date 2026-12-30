import bcrypt
import streamlit as st
from auth import create_user
from db import query


def tabel(data, kolom):
    st.dataframe(data, column_config=kolom, hide_index=True, width="stretch")


def show(user, menu):
    st.subheader(menu)
    users = query("SELECT id, username, role, created_at FROM users ORDER BY id",
                  fetch=True)
    files = query("SELECT original_name, original_size, encrypted_size, encrypt_ms "
                  "FROM files", fetch=True)
    logs = query("SELECT l.created_at, u.username, l.action, l.result, l.file_id "
                 "FROM activity_logs l LEFT JOIN users u ON u.id = l.user_id "
                 "ORDER BY l.id DESC", fetch=True)

    gagal = sum(x["result"] == "gagal" for x in logs)
    kartu = [("👥", "Pengguna", len(users), "#2563EB", "#60A5FA"),
             ("🔒", "File terenkripsi", len(files), "#7C3AED", "#A78BFA"),
             ("⚠️", "Aktivitas gagal", gagal, "#EA580C", "#FB923C")]

    for col, (ikon, label, nilai, c1, c2) in zip(st.columns(3), kartu):
        col.markdown(
            f'<div style="background:linear-gradient(135deg,{c1},{c2});'
            'border-radius:20px;padding:1.2rem 1.4rem;color:white;'
            'margin-bottom:1rem;box-shadow:0 10px 24px rgba(0,0,0,.12)">'
            f'<div style="font-size:1.6rem">{ikon}</div>'
            f'<div style="font-size:2.4rem;font-weight:800;line-height:1.2">{nilai}</div>'
            f'<div style="font-size:.95rem">{label}</div></div>',
            unsafe_allow_html=True)

    if menu == "Pengguna":
        tabel(users, {"id": "ID", "username": "Nama pengguna",
                      "role": "Peran", "created_at": "Dibuat"})
        kiri, kanan = st.columns(2, gap="medium")

        with kiri.container(border=True):
            st.markdown("**Tambah pengguna**")
            u = st.text_input("Nama pengguna", key="baru_nama")
            p = st.text_input("Kata sandi (min. 8)", type="password", key="baru_sandi")
            if st.button("Tambah", type="primary", width="stretch"):
                try:
                    create_user(u, p)
                    st.rerun()
                except Exception:
                    st.error("Gagal: nama sudah dipakai atau isian tidak valid")

        with kanan.container(border=True):
            st.markdown("**Ubah atau hapus pengguna**")
            t = st.selectbox("Pilih pengguna", users,
                             format_func=lambda x: x["username"])
            nama = st.text_input("Nama baru", value=t["username"], key=f"nama{t['id']}")
            sandi = st.text_input("Kata sandi baru (kosongkan jika tetap)",
                                  type="password", key=f"sandi{t['id']}")
            if st.button("Simpan perubahan", width="stretch"):
                if not nama or (sandi and not 8 <= len(sandi.encode()) <= 72):
                    st.error("Nama wajib diisi, kata sandi 8 sampai 72 byte")
                else:
                    try:
                        query("UPDATE users SET username=%s WHERE id=%s", (nama, t["id"]))
                        if sandi:
                            h = bcrypt.hashpw(sandi.encode(), bcrypt.gensalt()).decode()
                            query("UPDATE users SET password_hash=%s WHERE id=%s",
                                  (h, t["id"]))
                        st.success("Perubahan disimpan")
                    except Exception:
                        st.error("Gagal: nama sudah dipakai atau tidak valid")

            yakin = st.checkbox("Saya yakin ingin menghapus", key=f"hapus{t['id']}")
            if st.button("Hapus pengguna", disabled=not yakin, width="stretch"):
                punya = query("SELECT COUNT(*) AS n FROM files WHERE owner_id=%s",
                              (t["id"],), fetch=True)[0]["n"]
                if t["id"] == user["id"]:
                    st.error("Tidak bisa menghapus akun sendiri")
                elif punya:
                    st.error("Pengguna masih memiliki file")
                else:
                    query("UPDATE activity_logs SET user_id=NULL WHERE user_id=%s",
                          (t["id"],))
                    query("DELETE FROM users WHERE id=%s", (t["id"],))
                    st.rerun()

    elif menu == "Log aktivitas":
        tabel(logs, {"created_at": "Waktu", "username": "Pengguna", "action": "Aksi",
                     "result": "Hasil", "file_id": "ID file"})
    else:
        tabel(files, {"original_name": "Nama file",
                      "original_size": "Ukuran asli (byte)",
                      "encrypted_size": "Ukuran terenkripsi (byte)",
                      "encrypt_ms": "Waktu enkripsi (ms)"})