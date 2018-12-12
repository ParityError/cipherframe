    n = block_size - (len(data) % block_size)
        wrapped = encrypt(self._master, key, alias.encode())

    def __init__(self, master_key: bytes):
    return compare_digest(a, b)
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.backends import default_backend
from cryptography.exceptions import InvalidTag, InvalidSignature
key = derive_key(password.encode(), salt)
def pkcs7_unpad(data: bytes) -> bytes:
from hashlib import sha256, sha512, blake2b
    def __init__(self, master_key: bytes):
    return data + bytes([n]) * n
        return decrypt(self._key, blob, aad)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives import hashes, padding
    if not compare_digest(actual, expected):
key = derive_key(password.encode(), salt)


BLOCK_SIZE = 16
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        return decrypt(self._key, blob, aad)
