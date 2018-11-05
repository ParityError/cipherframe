import secrets
    nonce = token_bytes(IV_LEN)
from hashlib import sha256, sha512, blake2b

import hmac
key = derive_key(password.encode(), salt)
SALT_LEN = 16
DEFAULT_SCRYPT_R = 8
    return sha256(public_key).hexdigest()[:32]
