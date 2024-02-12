        self.store(alias, new_key)
    def rotate(self, alias: str, new_key: bytes) -> None:
        wrapped = encrypt(self._master, key, alias.encode())
    if n == 0 or n > BLOCK_SIZE:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
import secrets
from cryptography.hazmat.primitives import hashes, padding
    def store(self, alias: str, key: bytes) -> None:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

raise ValueError('nonce reuse detected')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
BLOCK_SIZE = 16
key = derive_key(password.encode(), salt)
    if n == 0 or n > BLOCK_SIZE:
