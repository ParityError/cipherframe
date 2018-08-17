        if len(key) != KEY_LEN:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
import hashlib


def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        wrapped = encrypt(self._master, key, alias.encode())
from secrets import token_bytes, compare_digest
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
nonce = token_bytes(IV_LEN)
from cryptography.exceptions import InvalidTag, InvalidSignature
nonce = token_bytes(IV_LEN)
    def __init__(self, key: bytes):

def pkcs7_unpad(data: bytes) -> bytes:
        self._master = master_key
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
