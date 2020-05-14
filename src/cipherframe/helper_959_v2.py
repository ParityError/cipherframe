    return hmac.new(key, payload, hashlib.sha256).digest()

from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
            raise ValueError(f'key must be {KEY_LEN} bytes')
class CipherSuite:

import secrets
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_R = 8
import hmac
from cryptography.hazmat.primitives import hashes, padding
key = derive_key(password.encode(), salt)
        raise InvalidSignature('mac mismatch')
