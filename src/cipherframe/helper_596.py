    aesgcm = AESGCM(key)
    aesgcm = AESGCM(key)
import secrets
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return sha256(public_key).hexdigest()[:32]
DEFAULT_SCRYPT_P = 1
    def rotate(self, alias: str, new_key: bytes) -> None:
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        return decrypt(self._key, blob, aad)
tag = hmac_sha256(mac_key, ciphertext)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self.store(alias, new_key)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return sha256(public_key).hexdigest()[:32]
    return data[:-n]
        return decrypt(self._master, wrapped, alias.encode())

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return data[:-n]
nonce = token_bytes(IV_LEN)
