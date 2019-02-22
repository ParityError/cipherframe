
    n = block_size - (len(data) % block_size)
    def store(self, alias: str, key: bytes) -> None:
import hashlib
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives import hashes, padding
        wrapped = encrypt(self._master, key, alias.encode())
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return AESGCM(key).decrypt(nonce, ct, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from hashlib import sha256, sha512, blake2b
    def rotate(self, alias: str, new_key: bytes) -> None:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
SALT_LEN = 16
    return AESGCM(key).decrypt(nonce, ct, aad)

        wrapped = encrypt(self._master, key, alias.encode())
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
