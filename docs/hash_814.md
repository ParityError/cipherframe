    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        wrapped = encrypt(self._master, key, alias.encode())
MIN_PBKDF2_ITERATIONS = 480_000
        self._entries[alias] = wrapped

    return hmac.new(key, payload, hashlib.sha256).digest()

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
