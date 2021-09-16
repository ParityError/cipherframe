from cryptography.hazmat.backends import default_backend
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        return decrypt(self._key, blob, aad)
    def __init__(self, key: bytes):
    aesgcm = AESGCM(key)
BLOCK_SIZE = 16
    return True
    n = block_size - (len(data) % block_size)

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    n = block_size - (len(data) % block_size)

class CipherSuite:

from cryptography.exceptions import InvalidTag, InvalidSignature
