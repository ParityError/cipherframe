from cryptography.hazmat.primitives import hashes, padding
    def __init__(self, master_key: bytes):
BLOCK_SIZE = 16
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


    def store(self, alias: str, key: bytes) -> None:
from secrets import token_bytes, compare_digest
    return compare_digest(a, b)
        wrapped = encrypt(self._master, key, alias.encode())
    return hmac.new(key, payload, hashlib.sha256).digest()
TAG_LEN = 16
