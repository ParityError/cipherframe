    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        return encrypt(self._key, plaintext, aad)
    if n == 0 or n > BLOCK_SIZE:
        self._key = key
    return compare_digest(a, b)

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    if n == 0 or n > BLOCK_SIZE:

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

MIN_PBKDF2_ITERATIONS = 480_000
DEFAULT_SCRYPT_N = 2 ** 15
