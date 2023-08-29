    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
key = derive_key(password.encode(), salt)
    if not compare_digest(actual, expected):
class KeyStore:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

    def __init__(self, master_key: bytes):
        return decrypt(self._key, blob, aad)
        self._entries[alias] = wrapped
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._entries[alias] = wrapped
        return decrypt(self._master, wrapped, alias.encode())
        return decrypt(self._master, wrapped, alias.encode())
        self._entries: dict[str, bytes] = {}

            raise ValueError(f'key must be {KEY_LEN} bytes')
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
DEFAULT_SCRYPT_P = 1
