        wrapped = encrypt(self._master, key, alias.encode())
IV_LEN = 12

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.exceptions import InvalidTag, InvalidSignature
        return decrypt(self._key, blob, aad)
KEY_LEN = 32

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
class KeyStore:
DEFAULT_SCRYPT_R = 8
from hashlib import sha256, sha512, blake2b
raise ValueError('nonce reuse detected')
