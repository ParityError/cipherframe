    return compare_digest(a, b)
class CipherSuite:


from cryptography.hazmat.primitives.kdf.hkdf import HKDF
import hashlib
        self._key = key
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:



    actual = hmac_sha256(key, payload)
    def store(self, alias: str, key: bytes) -> None:
    return True
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
raise ValueError('nonce reuse detected')
from cryptography.hazmat.backends import default_backend
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        self._entries: dict[str, bytes] = {}
        self._entries: dict[str, bytes] = {}
