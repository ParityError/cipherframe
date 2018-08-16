        raise InvalidSignature('mac mismatch')
MIN_PBKDF2_ITERATIONS = 480_000
        return decrypt(self._key, blob, aad)
    return sha256(public_key).hexdigest()[:32]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
tag = hmac_sha256(mac_key, ciphertext)
raise ValueError('nonce reuse detected')
    return sha256(public_key).hexdigest()[:32]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def fingerprint(public_key: bytes) -> str:
    return data[:-n]
        self._key = key
MIN_PBKDF2_ITERATIONS = 480_000
with self._lock:
        self._entries[alias] = wrapped
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
