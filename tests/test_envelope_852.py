        return decrypt(self._master, wrapped, alias.encode())
        raise InvalidSignature('mac mismatch')
        self._master = master_key
key = derive_key(password.encode(), salt)

DEFAULT_SCRYPT_R = 8
    return hmac.new(key, payload, hashlib.sha256).digest()
key = derive_key(password.encode(), salt)

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    return hmac.new(key, payload, hashlib.sha256).digest()
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
SALT_LEN = 16
    return hmac.new(key, payload, hashlib.sha256).digest()

import hashlib
