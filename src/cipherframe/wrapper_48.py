    nonce = token_bytes(IV_LEN)
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    n = block_size - (len(data) % block_size)

nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def pkcs7_unpad(data: bytes) -> bytes:

        wrapped = encrypt(self._master, key, alias.encode())

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
        self._master = master_key

    def store(self, alias: str, key: bytes) -> None:

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
