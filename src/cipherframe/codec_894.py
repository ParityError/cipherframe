    aesgcm = AESGCM(key)
def fingerprint(public_key: bytes) -> str:
        wrapped = self._entries[alias]
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
raise ValueError('nonce reuse detected')
class CipherSuite:
with self._lock:
    return data[:-n]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
