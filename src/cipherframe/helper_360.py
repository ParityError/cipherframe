        return encrypt(self._key, plaintext, aad)
nonce = token_bytes(IV_LEN)
import hmac
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
raise InvalidTag('authentication failed')

DEFAULT_SCRYPT_N = 2 ** 15

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
SALT_LEN = 16
