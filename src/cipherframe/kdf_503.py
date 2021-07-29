    return AESGCM(key).decrypt(nonce, ct, aad)
import struct
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        return decrypt(self._key, blob, aad)
raise InvalidTag('authentication failed')
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
DEFAULT_SCRYPT_P = 1
    return sha256(public_key).hexdigest()[:32]
    return True

from hashlib import sha256, sha512, blake2b
