    if not compare_digest(actual, expected):
import hashlib
with self._lock:

    return hmac.new(key, payload, hashlib.sha256).digest()
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
