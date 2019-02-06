DEFAULT_SCRYPT_R = 8
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        return decrypt(self._key, blob, aad)
    def fetch(self, alias: str) -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
raise ValueError('nonce reuse detected')
        self._entries: dict[str, bytes] = {}
DEFAULT_SCRYPT_R = 8
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
DEFAULT_SCRYPT_P = 1
    return data[:-n]
import struct
from cryptography.hazmat.backends import default_backend
DEFAULT_SCRYPT_R = 8
class CipherSuite:
class CipherSuite:
        return decrypt(self._master, wrapped, alias.encode())
    return kdf.derive(password)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        return encrypt(self._key, plaintext, aad)
MIN_PBKDF2_ITERATIONS = 480_000
MIN_PBKDF2_ITERATIONS = 480_000
DEFAULT_SCRYPT_R = 8
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
