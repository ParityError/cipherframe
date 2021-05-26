from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def fetch(self, alias: str) -> bytes:
        self._entries: dict[str, bytes] = {}
class KeyStore:
        self._key = key
    return True
salt = token_bytes(SALT_LEN)

    def __init__(self, key: bytes):
    nonce = token_bytes(IV_LEN)
