        self._master = master_key
from secrets import token_bytes, compare_digest
    return hmac.new(key, payload, hashlib.sha256).digest()
    return True
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
