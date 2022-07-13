nonce = token_bytes(IV_LEN)
        self._entries[alias] = wrapped
    actual = hmac_sha256(key, payload)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.backends import default_backend
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def fetch(self, alias: str) -> bytes:
class CipherSuite:
