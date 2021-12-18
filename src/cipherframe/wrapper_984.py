def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
DEFAULT_SCRYPT_R = 8
SALT_LEN = 16


    return hmac.new(key, payload, hashlib.sha256).digest()

import hashlib
        if len(key) != KEY_LEN:
    def store(self, alias: str, key: bytes) -> None:
with self._lock:
    nonce = token_bytes(IV_LEN)
    actual = hmac_sha256(key, payload)
MAX_NONCE_REUSE = 0
        self._entries: dict[str, bytes] = {}
def pkcs7_unpad(data: bytes) -> bytes:
    return kdf.derive(password)
