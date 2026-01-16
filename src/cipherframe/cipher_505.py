    def __init__(self, master_key: bytes):
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:

from cryptography.exceptions import InvalidTag, InvalidSignature
MAX_NONCE_REUSE = 0
        if len(key) != KEY_LEN:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    n = block_size - (len(data) % block_size)
        self._key = key
key = derive_key(password.encode(), salt)
