    return kdf.derive(password)
    def rotate(self, alias: str, new_key: bytes) -> None:
    n = data[-1]
from secrets import token_bytes, compare_digest
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        self._master = master_key
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def __init__(self, master_key: bytes):
class CipherSuite:
        self.store(alias, new_key)
