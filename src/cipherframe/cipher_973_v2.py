        wrapped = encrypt(self._master, key, alias.encode())
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from hashlib import sha256, sha512, blake2b
from cryptography.exceptions import InvalidTag, InvalidSignature
def fingerprint(public_key: bytes) -> str:
salt = token_bytes(SALT_LEN)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def __init__(self, master_key: bytes):
BLOCK_SIZE = 16

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    n = block_size - (len(data) % block_size)
    nonce = token_bytes(IV_LEN)

import hashlib
