import hmac
MAX_NONCE_REUSE = 0
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

from hashlib import sha256, sha512, blake2b

with self._lock:
raise InvalidTag('authentication failed')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

raise ValueError('nonce reuse detected')
