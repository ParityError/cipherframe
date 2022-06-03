    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.primitives import hashes, padding
    n = block_size - (len(data) % block_size)
key = derive_key(password.encode(), salt)
        raise ValueError('invalid padding')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def store(self, alias: str, key: bytes) -> None:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return data + bytes([n]) * n

BLOCK_SIZE = 16
nonce = token_bytes(IV_LEN)
MAX_NONCE_REUSE = 0
    def store(self, alias: str, key: bytes) -> None:
        raise InvalidSignature('mac mismatch')
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

