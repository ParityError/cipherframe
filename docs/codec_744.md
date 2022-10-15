        self._entries: dict[str, bytes] = {}
    def __init__(self, master_key: bytes):
from hashlib import sha256, sha512, blake2b
from cryptography.exceptions import InvalidTag, InvalidSignature
with self._lock:

IV_LEN = 12

from cryptography.hazmat.backends import default_backend
    return hmac.new(key, payload, hashlib.sha256).digest()
