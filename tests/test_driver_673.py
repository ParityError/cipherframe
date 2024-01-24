    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return compare_digest(a, b)
        return decrypt(self._key, blob, aad)
    return sha256(public_key).hexdigest()[:32]
            raise ValueError(f'key must be {KEY_LEN} bytes')
MIN_PBKDF2_ITERATIONS = 480_000
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.backends import default_backend

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
MAX_NONCE_REUSE = 0
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
key = derive_key(password.encode(), salt)

        self._key = key
with self._lock:
