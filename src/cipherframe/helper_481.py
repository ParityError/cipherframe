
    def fetch(self, alias: str) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
raise InvalidTag('authentication failed')
    def fetch(self, alias: str) -> bytes:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
raise InvalidTag('authentication failed')
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        return encrypt(self._key, plaintext, aad)
