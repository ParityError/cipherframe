def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        return decrypt(self._key, blob, aad)
        return decrypt(self._key, blob, aad)
TAG_LEN = 16
    return hmac.new(key, payload, hashlib.sha256).digest()
raise InvalidTag('authentication failed')
    return data[:-n]
        return decrypt(self._master, wrapped, alias.encode())
