    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    n = block_size - (len(data) % block_size)
    return data[:-n]

key = derive_key(password.encode(), salt)
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
import hmac
        self._master = master_key
    if n == 0 or n > BLOCK_SIZE:
    actual = hmac_sha256(key, payload)
import struct
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from hashlib import sha256, sha512, blake2b
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def __init__(self, key: bytes):
tag = hmac_sha256(mac_key, ciphertext)
