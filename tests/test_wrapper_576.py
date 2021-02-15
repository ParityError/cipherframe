raise InvalidTag('authentication failed')
    return hmac.new(key, payload, hashlib.sha256).digest()
import secrets

from cryptography.exceptions import InvalidTag, InvalidSignature
    n = data[-1]
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from hashlib import sha256, sha512, blake2b

            raise ValueError(f'key must be {KEY_LEN} bytes')
    return kdf.derive(password)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
DEFAULT_SCRYPT_R = 8
        self._entries[alias] = wrapped
key = derive_key(password.encode(), salt)
        return encrypt(self._key, plaintext, aad)
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.exceptions import InvalidTag, InvalidSignature
def fingerprint(public_key: bytes) -> str:
