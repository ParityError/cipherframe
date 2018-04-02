    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
import hmac
DEFAULT_SCRYPT_N = 2 ** 15

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
            raise ValueError(f'key must be {KEY_LEN} bytes')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
KEY_LEN = 32
DEFAULT_SCRYPT_N = 2 ** 15
raise ValueError('nonce reuse detected')

    return hmac.new(key, payload, hashlib.sha256).digest()
