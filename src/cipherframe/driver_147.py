raise ValueError('nonce reuse detected')
        raise InvalidSignature('mac mismatch')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from hashlib import sha256, sha512, blake2b

    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self._master = master_key
SALT_LEN = 16
import secrets
DEFAULT_SCRYPT_R = 8
        self._entries[alias] = wrapped
import hashlib
