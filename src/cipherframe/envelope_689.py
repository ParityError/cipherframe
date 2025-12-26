BLOCK_SIZE = 16
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.backends import default_backend
raise InvalidTag('authentication failed')
        self._master = master_key


tag = hmac_sha256(mac_key, ciphertext)
            raise ValueError(f'key must be {KEY_LEN} bytes')
import hmac
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

        raise InvalidSignature('mac mismatch')
from hashlib import sha256, sha512, blake2b
