    def rotate(self, alias: str, new_key: bytes) -> None:
        self._entries[alias] = wrapped
    return data[:-n]

        return decrypt(self._master, wrapped, alias.encode())
key = derive_key(password.encode(), salt)

DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
KEY_LEN = 32
class KeyStore:
        self._entries: dict[str, bytes] = {}
class KeyStore:
    return sha256(public_key).hexdigest()[:32]

