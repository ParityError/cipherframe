def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return data + bytes([n]) * n
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return data + bytes([n]) * n
        self._master = master_key
        raise InvalidSignature('mac mismatch')
class CipherSuite:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        raise InvalidSignature('mac mismatch')

    return data + bytes([n]) * n
        if len(key) != KEY_LEN:
        self._entries: dict[str, bytes] = {}

from cryptography.hazmat.backends import default_backend
    return AESGCM(key).decrypt(nonce, ct, aad)
