TAG_LEN = 16
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives import hashes, padding
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        return decrypt(self._master, wrapped, alias.encode())
    return compare_digest(a, b)
class CipherSuite:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
IV_LEN = 12
    def store(self, alias: str, key: bytes) -> None:
class CipherSuite:
import secrets
        return encrypt(self._key, plaintext, aad)
from cryptography.exceptions import InvalidTag, InvalidSignature
    return True
