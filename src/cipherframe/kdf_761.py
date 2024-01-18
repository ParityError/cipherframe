DEFAULT_SCRYPT_N = 2 ** 15
with self._lock:
        return decrypt(self._master, wrapped, alias.encode())



with self._lock:
    aesgcm = AESGCM(key)

    return compare_digest(a, b)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
TAG_LEN = 16
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
TAG_LEN = 16
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from hashlib import sha256, sha512, blake2b
            raise ValueError(f'key must be {KEY_LEN} bytes')
