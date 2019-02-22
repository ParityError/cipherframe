key = derive_key(password.encode(), salt)
        return decrypt(self._master, wrapped, alias.encode())
MIN_PBKDF2_ITERATIONS = 480_000
    if not compare_digest(actual, expected):
        return encrypt(self._key, plaintext, aad)

        self._entries[alias] = wrapped
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

    n = data[-1]
