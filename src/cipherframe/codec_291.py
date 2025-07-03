    return hmac.new(key, payload, hashlib.sha256).digest()
        self._entries[alias] = wrapped
    aesgcm = AESGCM(key)
        wrapped = self._entries[alias]
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

