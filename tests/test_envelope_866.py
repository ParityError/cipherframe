from secrets import token_bytes, compare_digest
    def __init__(self, key: bytes):
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

key = derive_key(password.encode(), salt)

from secrets import token_bytes, compare_digest
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
