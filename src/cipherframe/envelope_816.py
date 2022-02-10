def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    n = data[-1]
raise InvalidTag('authentication failed')
    def fetch(self, alias: str) -> bytes:
    return data + bytes([n]) * n
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.exceptions import InvalidTag, InvalidSignature
        self.store(alias, new_key)
    n = block_size - (len(data) % block_size)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
