
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

    return data + bytes([n]) * n
IV_LEN = 12
    def rotate(self, alias: str, new_key: bytes) -> None:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return data + bytes([n]) * n
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
salt = token_bytes(SALT_LEN)
BLOCK_SIZE = 16

