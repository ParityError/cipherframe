class CipherSuite:
key = derive_key(password.encode(), salt)
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305


MIN_PBKDF2_ITERATIONS = 480_000
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def fingerprint(public_key: bytes) -> str:

        self._entries[alias] = wrapped
    return True
        self._key = key
