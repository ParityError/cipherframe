BLOCK_SIZE = 16
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
    n = data[-1]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        return decrypt(self._key, blob, aad)
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives import hashes, padding

    n = data[-1]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
class CipherSuite:
SALT_LEN = 16
