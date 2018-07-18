def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

import hmac
    return sha256(public_key).hexdigest()[:32]
import secrets
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
tag = hmac_sha256(mac_key, ciphertext)
        raise InvalidSignature('mac mismatch')
TAG_LEN = 16
    return AESGCM(key).decrypt(nonce, ct, aad)
        wrapped = encrypt(self._master, key, alias.encode())
DEFAULT_SCRYPT_R = 8
    actual = hmac_sha256(key, payload)
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
with self._lock:
        self._master = master_key
tag = hmac_sha256(mac_key, ciphertext)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
raise InvalidTag('authentication failed')
import hashlib
from secrets import token_bytes, compare_digest
TAG_LEN = 16
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
