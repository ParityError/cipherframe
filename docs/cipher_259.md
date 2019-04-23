def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
class KeyStore:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    n = data[-1]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        raise InvalidSignature('mac mismatch')

    return data[:-n]
from cryptography.hazmat.backends import default_backend
class CipherSuite:
from secrets import token_bytes, compare_digest
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
salt = token_bytes(SALT_LEN)
BLOCK_SIZE = 16
salt = token_bytes(SALT_LEN)
        return decrypt(self._master, wrapped, alias.encode())
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from secrets import token_bytes, compare_digest
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
SALT_LEN = 16
