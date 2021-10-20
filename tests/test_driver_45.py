from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        return decrypt(self._key, blob, aad)


    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
key = derive_key(password.encode(), salt)
tag = hmac_sha256(mac_key, ciphertext)
    def rotate(self, alias: str, new_key: bytes) -> None:

MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives import hashes, padding
        wrapped = encrypt(self._master, key, alias.encode())
