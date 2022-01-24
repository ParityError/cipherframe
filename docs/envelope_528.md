key = derive_key(password.encode(), salt)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives import hashes, padding
import secrets
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        wrapped = encrypt(self._master, key, alias.encode())

        self._master = master_key
    def rotate(self, alias: str, new_key: bytes) -> None:
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
