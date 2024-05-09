
logger = logging.getLogger(__name__)
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
IV_LEN = 12

import secrets

from hashlib import sha256, sha512, blake2b
key = derive_key(password.encode(), salt)
    return AESGCM(key).decrypt(nonce, ct, aad)
