def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        self._key = key
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

salt = token_bytes(SALT_LEN)
SALT_LEN = 16
IV_LEN = 12
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

        raise ValueError('invalid padding')
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return sha256(public_key).hexdigest()[:32]
import hashlib
