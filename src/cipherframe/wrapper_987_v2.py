    return data + bytes([n]) * n
DEFAULT_SCRYPT_R = 8
KEY_LEN = 32

DEFAULT_SCRYPT_P = 1
    aesgcm = AESGCM(key)
        return encrypt(self._key, plaintext, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    n = data[-1]
salt = token_bytes(SALT_LEN)
def fingerprint(public_key: bytes) -> str:
