import streamlit as st


def gaya():
    st.markdown("""<style>
.block-container { max-width: 1150px; padding-top: 4rem; }
.stButton button, .stDownloadButton button { width: 100%; border-radius: 999px; }
[data-testid="stFileUploaderDropzone"] {
    border: 2px dashed #93B4F5; border-radius: 20px;
    padding: 3rem 1rem; background: #F5F8FF; }
.st-key-kartu {
    background: white; border-radius: 28px; padding: 2rem;
    box-shadow: 0 20px 50px rgba(30, 64, 175, .15); }
.lencana { display: inline-block; padding: .35rem 1rem; border-radius: 999px;
    background: #EEF3FF; color: #1E40AF; font-size: .85rem; font-weight: 600; }
.judul { font-size: 3.6rem; font-weight: 800; line-height: 1.1;
    color: #111827; margin: 1.2rem 0; }
.judul span { color: #2563EB; }
.ket { font-size: 1.1rem; color: #6B7280; margin-bottom: 1.5rem; }
.fitur { display: flex; gap: .8rem; flex-wrap: wrap; }
.fitur div { background: white; border: 1px solid #E5E7EB; border-radius: 16px;
    padding: .8rem 1rem; box-shadow: 0 6px 16px rgba(0, 0, 0, .06); }

    .stApp {
    background:
        radial-gradient(circle at 10% 15%, #DBE7FF 0, transparent 35%),
        radial-gradient(circle at 90% 85%, #E9DDFF 0, transparent 35%),
        linear-gradient(135deg, #F7FAFF, #EEF3FF); }
[data-testid="stHeader"] { background: transparent; }
.block-container:has(.st-key-kartu) {
    min-height: 100vh; display: flex; flex-direction: column;
    justify-content: center; padding-top: 2rem; padding-bottom: 2rem; }
</style>""", unsafe_allow_html=True)


def hero():
    st.markdown(
        '<span class="lencana">AES-256-GCM</span>'
        '<div class="judul">Pengamanan<br><span>Dokumen Digital.</span></div>'
        '<div class="ket">Lindungi dokumen administratif dengan kata sandi. '
        'Perubahan pada file terenkripsi akan terdeteksi.</div>'
        '<div class="fitur"><div>🔒 Terenkripsi</div>'
        '<div>🛡️ Cek keutuhan</div><div>📄 Maks. 2 MB</div></div>',
        unsafe_allow_html=True)


def header():
    st.markdown('<div class="judul" style="font-size:2rem">🔐 Pengamanan '
                '<span>Dokumen</span></div>', unsafe_allow_html=True)