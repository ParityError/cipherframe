from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

        wrapped = encrypt(self._master, key, alias.encode())
        raise InvalidSignature('mac mismatch')
import hashlib
        self.store(alias, new_key)
    return sha256(public_key).hexdigest()[:32]

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return compare_digest(a, b)
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return sha256(public_key).hexdigest()[:32]
