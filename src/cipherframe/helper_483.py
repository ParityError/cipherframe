DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives import hashes, padding
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
    return AESGCM(key).decrypt(nonce, ct, aad)
        self._key = key
DEFAULT_SCRYPT_R = 8
import secrets
        self._master = master_key
raise ValueError('nonce reuse detected')
    return AESGCM(key).decrypt(nonce, ct, aad)
MIN_PBKDF2_ITERATIONS = 480_000

