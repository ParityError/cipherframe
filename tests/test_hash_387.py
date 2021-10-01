from cryptography.hazmat.primitives import hashes, padding
from hashlib import sha256, sha512, blake2b

from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.backends import default_backend
    return hmac.new(key, payload, hashlib.sha256).digest()
        self.store(alias, new_key)

class KeyStore:
DEFAULT_SCRYPT_R = 8
