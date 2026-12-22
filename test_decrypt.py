
from crypto_utils import (
    encrypt_file,
    decrypt_file,
    verify_sha256,
    bit_error_rate
)


# Data contoh yang akan diuji.
original_data = (
    b"Dokumen rahasia administrasi kampus. "
    b"Pengujian AES-256-GCM."
)

password = "PasswordAman123"
owner_id = 1


print("=== TEST DEKRIPSI AES-256-GCM ===")

# 1. Enkripsi data.
encrypted = encrypt_file(
    original_data,
    password,
    owner_id
)

print("[OK] Enkripsi berhasil.")

# 2. Dekripsi menggunakan password yang benar.
decrypted_data = decrypt_file(
    ciphertext=encrypted["ciphertext"],
    password=password,
    salt=encrypted["salt"],
    nonce=encrypted["nonce"],
    tag=encrypted["tag"],
    file_id=encrypted["file_id"],
    owner_id=owner_id
)

print("[OK] Dekripsi dengan password benar berhasil.")

# 3. Periksa SHA-256.
hash_match = verify_sha256(
    decrypted_data,
    encrypted["sha256"]
)

assert hash_match, "SHA-256 tidak cocok!"

print("[OK] SHA-256 cocok.")

# 4. Hitung Bit Error Rate.
ber = bit_error_rate(
    original_data,
    decrypted_data
)

assert ber == 0.0, "BER seharusnya 0!"

print(f"[OK] BER = {ber}")

# 5. Uji password yang salah.
try:
    decrypt_file(
        ciphertext=encrypted["ciphertext"],
        password="PasswordSalah123",
        salt=encrypted["salt"],
        nonce=encrypted["nonce"],
        tag=encrypted["tag"],
        file_id=encrypted["file_id"],
        owner_id=owner_id
    )

    raise AssertionError("Password salah seharusnya ditolak!")

except ValueError:
    print("[OK] Password salah berhasil ditolak.")

# 6. Uji ciphertext yang dimodifikasi.
tampered_ciphertext = bytearray(encrypted["ciphertext"])

# Mengubah satu byte ciphertext.
tampered_ciphertext[0] ^= 1

try:
    decrypt_file(
        ciphertext=bytes(tampered_ciphertext),
        password=password,
        salt=encrypted["salt"],
        nonce=encrypted["nonce"],
        tag=encrypted["tag"],
        file_id=encrypted["file_id"],
        owner_id=owner_id
    )

    raise AssertionError("Ciphertext yang dimodifikasi seharusnya ditolak!")

except ValueError:
    print("[OK] Ciphertext yang dimodifikasi berhasil ditolak.")

print("\n=== SEMUA PENGUJIAN BERHASIL ===")
