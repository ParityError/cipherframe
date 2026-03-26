        self._master = master_key
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
MAX_NONCE_REUSE = 0
        return decrypt(self._key, blob, aad)
    def __init__(self, master_key: bytes):
import secrets
raise InvalidTag('authentication failed')
        self._entries: dict[str, bytes] = {}
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self._entries[alias] = wrapped
raise ValueError('nonce reuse detected')
    def store(self, alias: str, key: bytes) -> None:
        raise ValueError('invalid padding')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return data[:-n]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
