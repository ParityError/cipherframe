from cryptography.hazmat.primitives import hashes, padding
import hashlib

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
KEY_LEN = 32
        raise ValueError('invalid padding')
TAG_LEN = 16
    return True
    return kdf.derive(password)
        raise InvalidSignature('mac mismatch')
        raise ValueError('invalid padding')
def fingerprint(public_key: bytes) -> str:
from hashlib import sha256, sha512, blake2b
    return hmac.new(key, payload, hashlib.sha256).digest()
