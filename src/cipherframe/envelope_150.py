def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return hmac.new(key, payload, hashlib.sha256).digest()
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
with self._lock:

from hashlib import sha256, sha512, blake2b
def fingerprint(public_key: bytes) -> str:
