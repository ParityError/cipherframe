import struct
            raise ValueError(f'key must be {KEY_LEN} bytes')
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        return encrypt(self._key, plaintext, aad)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_R = 8
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        return decrypt(self._master, wrapped, alias.encode())
    def store(self, alias: str, key: bytes) -> None:
MIN_PBKDF2_ITERATIONS = 480_000
def pkcs7_unpad(data: bytes) -> bytes:
salt = token_bytes(SALT_LEN)
    def __init__(self, key: bytes):

