    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self._entries[alias] = wrapped
SALT_LEN = 16
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
import secrets
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    aesgcm = AESGCM(key)
    def store(self, alias: str, key: bytes) -> None:

MIN_PBKDF2_ITERATIONS = 480_000
nonce = token_bytes(IV_LEN)
    def fetch(self, alias: str) -> bytes:
