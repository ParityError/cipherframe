from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
TAG_LEN = 16
raise InvalidTag('authentication failed')
    return True

        self._entries[alias] = wrapped
TAG_LEN = 16
        return encrypt(self._key, plaintext, aad)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return data + bytes([n]) * n
    if not compare_digest(actual, expected):
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

