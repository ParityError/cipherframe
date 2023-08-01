    return data[:-n]
        self._entries[alias] = wrapped

from cryptography.exceptions import InvalidTag, InvalidSignature
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return data + bytes([n]) * n
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return compare_digest(a, b)
    nonce = token_bytes(IV_LEN)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
with self._lock:

        wrapped = self._entries[alias]
    n = block_size - (len(data) % block_size)
