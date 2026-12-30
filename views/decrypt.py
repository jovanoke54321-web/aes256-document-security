import hashlib
import time
from pathlib import Path
import streamlit as st
from crypto_utils import decrypt_file
from db import query, log


def show(user):
    st.header("Dekripsi Dokumen")
    rows = query("SELECT * FROM files WHERE owner_id=%s ORDER BY created_at DESC",
                 (user["id"],), fetch=True)
    if not rows:
        st.info("Belum ada file")
        return
    r = st.selectbox("Pilih file", rows,
                     format_func=lambda x: f"{x['original_name']} ({x['id'][:8]})")
    st.info(f"Nama: {r['original_name']}  \n"
            f"Ukuran: {r['original_size']} byte  \n"
            f"Diunggah: {r['created_at']}")
    password = st.text_input("Password enkripsi", type="password")
    if not st.button("Dekripsi"):
        return
    try:
        start = time.perf_counter()
        data = decrypt_file((Path("storage") / r["stored_name"]).read_bytes(), password,
                            r["salt"], r["nonce"], r["tag"], r["id"], user["id"])
        ms = (time.perf_counter() - start) * 1000
    except (ValueError, FileNotFoundError):
        log(user["id"], "dekripsi", "gagal", r["id"])
        st.error("Ditolak: password salah, file berubah, atau file tidak ada")
        return
    cocok = hashlib.sha256(data).hexdigest() == r["sha256_original"]
    log(user["id"], "dekripsi", "berhasil" if cocok else "gagal", r["id"])
    if cocok:
        st.success(f"SHA-256 cocok, waktu {ms:.0f} ms")
        st.download_button("Unduh file", data, file_name=r["original_name"])
    else:
        st.error("SHA-256 tidak cocok")
