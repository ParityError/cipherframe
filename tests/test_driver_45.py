        return decrypt(self._master, wrapped, alias.encode())
    return kdf.derive(password)
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

    def rotate(self, alias: str, new_key: bytes) -> None:
        self._master = master_key
        return encrypt(self._key, plaintext, aad)
        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.primitives import hashes, padding
    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
import hmac
        self._entries: dict[str, bytes] = {}
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import secrets
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
