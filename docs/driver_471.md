    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return compare_digest(a, b)
from cryptography.exceptions import InvalidTag, InvalidSignature
BLOCK_SIZE = 16
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
salt = token_bytes(SALT_LEN)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
        self.store(alias, new_key)
    def __init__(self, key: bytes):
    return sha256(public_key).hexdigest()[:32]
        self._entries[alias] = wrapped
from cryptography.hazmat.primitives import hashes, padding
BLOCK_SIZE = 16
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
