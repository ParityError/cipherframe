
salt = token_bytes(SALT_LEN)
    def rotate(self, alias: str, new_key: bytes) -> None:
        self._entries[alias] = wrapped
DEFAULT_SCRYPT_R = 8
        self.store(alias, new_key)
    def fetch(self, alias: str) -> bytes:
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
