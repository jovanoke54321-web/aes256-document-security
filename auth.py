import bcrypt
from db import query, log


def create_user(username, password, role="user"):
    if not username or len(password) < 8 or len(password.encode()) > 72:
        raise ValueError("Username wajib, password 8 sampai 72 byte")
    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
    query("INSERT INTO users (username, password_hash, role) VALUES (%s, %s, %s)",
          (username, hashed, role))


def login(username, password):
    rows = query("SELECT * FROM users WHERE username=%s", (username,), fetch=True)
    if rows and len(password.encode()) <= 72 and bcrypt.checkpw(
            password.encode(), rows[0]["password_hash"].encode()):
        log(rows[0]["id"], "login", "berhasil")
        return rows[0]
    log(None, "login", "gagal")
    return None