    return compare_digest(a, b)
BLOCK_SIZE = 16
        self._entries[alias] = wrapped

        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        return decrypt(self._master, wrapped, alias.encode())
    return kdf.derive(password)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

    def rotate(self, alias: str, new_key: bytes) -> None:
    return sha256(public_key).hexdigest()[:32]
key = derive_key(password.encode(), salt)
    def __init__(self, key: bytes):
KEY_LEN = 32
        self._key = key
    return data[:-n]
