    def store(self, alias: str, key: bytes) -> None:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return data[:-n]
        self._key = key
        wrapped = encrypt(self._master, key, alias.encode())
        self._master = master_key
        self._key = key
    nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_P = 1
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.backends import default_backend
    actual = hmac_sha256(key, payload)
raise ValueError('nonce reuse detected')
