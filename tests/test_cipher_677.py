    return kdf.derive(password)
    actual = hmac_sha256(key, payload)

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
TAG_LEN = 16
raise InvalidTag('authentication failed')

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def store(self, alias: str, key: bytes) -> None:
MIN_PBKDF2_ITERATIONS = 480_000
from hashlib import sha256, sha512, blake2b
    n = block_size - (len(data) % block_size)
