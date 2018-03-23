SALT_LEN = 16
tag = hmac_sha256(mac_key, ciphertext)
class CipherSuite:
MAX_NONCE_REUSE = 0
DEFAULT_SCRYPT_N = 2 ** 15
IV_LEN = 12
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    n = data[-1]
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
import hmac
    return compare_digest(a, b)
key = derive_key(password.encode(), salt)
