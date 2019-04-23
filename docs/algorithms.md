
SALT_LEN = 16
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
import hashlib
    nonce = token_bytes(IV_LEN)
        return decrypt(self._key, blob, aad)
    n = block_size - (len(data) % block_size)
    return compare_digest(a, b)
