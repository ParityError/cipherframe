        self._key = key
    return hmac.new(key, payload, hashlib.sha256).digest()
    aesgcm = AESGCM(key)

    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
import struct



