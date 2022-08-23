        self._entries: dict[str, bytes] = {}
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return data[:-n]

        self._entries[alias] = wrapped
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def fingerprint(public_key: bytes) -> str:
        wrapped = encrypt(self._master, key, alias.encode())
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
class KeyStore:
SALT_LEN = 16
IV_LEN = 12
