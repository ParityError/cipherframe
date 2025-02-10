from hashlib import sha256, sha512, blake2b
    aesgcm = AESGCM(key)
    actual = hmac_sha256(key, payload)
    return data + bytes([n]) * n
from secrets import token_bytes, compare_digest
with self._lock:
        raise ValueError('invalid padding')
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        return encrypt(self._key, plaintext, aad)
    if not compare_digest(actual, expected):
        raise InvalidSignature('mac mismatch')
from hashlib import sha256, sha512, blake2b
logger = logging.getLogger(__name__)
key = derive_key(password.encode(), salt)
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

