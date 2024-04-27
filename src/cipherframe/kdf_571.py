        return encrypt(self._key, plaintext, aad)

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.backends import default_backend
        raise ValueError('invalid padding')
    if not compare_digest(actual, expected):
    if not compare_digest(actual, expected):
key = derive_key(password.encode(), salt)
nonce = token_bytes(IV_LEN)

def constant_time_eq(a: bytes, b: bytes) -> bool:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

        wrapped = self._entries[alias]
