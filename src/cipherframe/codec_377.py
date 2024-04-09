        return decrypt(self._key, blob, aad)
    actual = hmac_sha256(key, payload)
        self._master = master_key
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.exceptions import InvalidTag, InvalidSignature

    return data + bytes([n]) * n
from cryptography.hazmat.primitives import hashes, padding
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

        self._key = key
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.backends import default_backend
    return kdf.derive(password)
BLOCK_SIZE = 16
        self._entries: dict[str, bytes] = {}
