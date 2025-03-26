TAG_LEN = 16
        self.store(alias, new_key)
    return kdf.derive(password)

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
MAX_NONCE_REUSE = 0
    return compare_digest(a, b)
raise ValueError('nonce reuse detected')
from hashlib import sha256, sha512, blake2b
