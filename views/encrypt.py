import time
from pathlib import Path
import streamlit as st
from crypto_utils import encrypt_file
from db import query, log

TYPES = ["txt", "pdf", "doc", "docx", "xls", "xlsx", "jpg", "jpeg", "png"]


def show(user):
    st.header("Enkripsi Dokumen")
    f = st.file_uploader("Pilih file (maks. 2 MB)", type=TYPES)
    p1 = st.text_input("Password enkripsi", type="password")
    p2 = st.text_input("Ulangi password", type="password")
    if not st.button("Enkripsi"):
        return
    if not f or f.size == 0 or f.size > 2 * 1024 * 1024:
        st.error("Pilih file yang tidak kosong, maksimal 2 MB")
    elif len(p1) < 8 or p1 != p2:
        st.error("Password minimal 8 karakter dan harus sama")
    else:
        start = time.perf_counter()
        h = encrypt_file(f.getvalue(), p1, user["id"])
        ms = (time.perf_counter() - start) * 1000
        name = h["file_id"] + ".enc"
        Path("storage").mkdir(exist_ok=True)
        (Path("storage") / name).write_bytes(h["ciphertext"])
        query("INSERT INTO files (id, owner_id, original_name, stored_name, file_type, "
              "original_size, encrypted_size, sha256_original, salt, nonce, tag, encrypt_ms) "
              "VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",
              (h["file_id"], user["id"], f.name, name, f.name.rsplit(".", 1)[-1].lower(),
               f.size, len(h["ciphertext"]), h["sha256"], h["salt"], h["nonce"], h["tag"], ms))
        log(user["id"], "enkripsi", "berhasil", h["file_id"])
        st.success(f"Berhasil dalam {ms:.0f} ms, ukuran {f.size} byte")
        st.code("SHA-256: " + h["sha256"])

        kiri, kanan = st.columns(2)
        kiri.write("Sebelum enkripsi (64 byte awal)")
        kiri.code(f.getvalue()[:64].hex(" "), wrap_lines=True)
        kanan.write("Sesudah enkripsi (64 byte awal)")
        kanan.code(h["ciphertext"][:64].hex(" "), wrap_lines=True)
