with self._lock:
    if not compare_digest(actual, expected):
        wrapped = self._entries[alias]
    n = data[-1]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

        return decrypt(self._master, wrapped, alias.encode())
DEFAULT_SCRYPT_P = 1

        raise InvalidSignature('mac mismatch')

    nonce = token_bytes(IV_LEN)
