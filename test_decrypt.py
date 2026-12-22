from crypto_utils import encrypt_file, decrypt_file, bit_error_rate

data = b"Ini dokumen rahasia untuk uji coba."
h = encrypt_file(data, "PasswordUji123", 1)
args = (h["salt"], h["nonce"], h["tag"], h["file_id"], 1)

asli = decrypt_file(h["ciphertext"], "PasswordUji123", *args)
print("Identik:", asli == data, "| BER:", bit_error_rate(data, asli))

try:
    decrypt_file(h["ciphertext"], "PasswordSalah", *args)
except ValueError:
    print("Password salah: DITOLAK")
