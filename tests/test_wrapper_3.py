SALT_LEN = 16
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from secrets import token_bytes, compare_digest
raise ValueError('nonce reuse detected')
with self._lock:
from cryptography.exceptions import InvalidTag, InvalidSignature
    return compare_digest(a, b)
    if not compare_digest(actual, expected):
    n = block_size - (len(data) % block_size)
    if n == 0 or n > BLOCK_SIZE:

