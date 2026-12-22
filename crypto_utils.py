
import hashlib
import uuid

from Crypto.Cipher import AES
from Crypto.Hash import SHA256
from Crypto.Protocol.KDF import PBKDF2
from Crypto.Random import get_random_bytes


ITERATIONS = 600_000


def derive_key(password: str, salt: bytes) -> bytes:
    """Menghasilkan kunci AES 256-bit dari password menggunakan PBKDF2."""
    return PBKDF2(
        password.encode("utf-8"),
        salt,
        dkLen=32,
        count=ITERATIONS,
        hmac_hash_module=SHA256
    )


def encrypt_file(data: bytes, password: str, owner_id: int) -> dict:
    """Mengenkripsi data menggunakan AES-256-GCM."""

    if len(password) < 8:
        raise ValueError("Password minimal 8 karakter.")

    file_id = str(uuid.uuid4())
    salt = get_random_bytes(16)
    nonce = get_random_bytes(12)

    key = derive_key(password, salt)

    cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)

    # AAD mengikat ciphertext dengan ID file dan pemiliknya.
    cipher.update(f"{file_id}:{owner_id}".encode("utf-8"))

    ciphertext, tag = cipher.encrypt_and_digest(data)

    return {
        "file_id": file_id,
        "ciphertext": ciphertext,
        "salt": salt,
        "nonce": nonce,
        "tag": tag,
        "sha256": hashlib.sha256(data).hexdigest()
    }


def decrypt_file(
    ciphertext: bytes,
    password: str,
    salt: bytes,
    nonce: bytes,
    tag: bytes,
    file_id: str,
    owner_id: int
) -> bytes:
    """Mendekripsi ciphertext dan memverifikasi autentikasinya."""

    key = derive_key(password, bytes(salt))

    cipher = AES.new(
        key,
        AES.MODE_GCM,
        nonce=bytes(nonce)
    )

    # AAD harus sama persis dengan yang digunakan saat enkripsi.
    cipher.update(f"{file_id}:{owner_id}".encode("utf-8"))

    # Akan gagal jika password, ciphertext, tag, atau AAD tidak cocok.
    return cipher.decrypt_and_verify(
        bytes(ciphertext),
        bytes(tag)
    )


def verify_sha256(data: bytes, expected_hash: str) -> bool:
    """Membandingkan SHA-256 hasil dekripsi dengan hash file asli."""

    actual_hash = hashlib.sha256(data).hexdigest()
    return actual_hash == expected_hash


def bit_error_rate(original: bytes, decrypted: bytes) -> float:
    """Menghitung rasio bit yang berbeda antara dua data."""

    total_bits = max(len(original), len(decrypted)) * 8

    if total_bits == 0:
        return 0.0

    different_bits = sum(
        bin(a ^ b).count("1")
        for a, b in zip(original, decrypted)
    )

    # Memperhitungkan bit yang tidak memiliki pasangan karena panjang berbeda.
    different_bits += abs(len(original) - len(decrypted)) * 8

    return different_bits / total_bits
