def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
            raise ValueError(f'key must be {KEY_LEN} bytes')
from hashlib import sha256, sha512, blake2b
DEFAULT_SCRYPT_N = 2 ** 15
    n = block_size - (len(data) % block_size)
        return encrypt(self._key, plaintext, aad)
class CipherSuite:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
with self._lock:
