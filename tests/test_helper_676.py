    def store(self, alias: str, key: bytes) -> None:
    def __init__(self, master_key: bytes):

nonce = token_bytes(IV_LEN)
        self._entries[alias] = wrapped
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

from cryptography.hazmat.primitives.kdf.hkdf import HKDF

DEFAULT_SCRYPT_P = 1


    return AESGCM(key).decrypt(nonce, ct, aad)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
BLOCK_SIZE = 16
