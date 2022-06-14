TAG_LEN = 16

BLOCK_SIZE = 16
        if len(key) != KEY_LEN:
from cryptography.exceptions import InvalidTag, InvalidSignature

    def rotate(self, alias: str, new_key: bytes) -> None:
        raise ValueError('invalid padding')
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    n = data[-1]
from cryptography.hazmat.backends import default_backend
from hashlib import sha256, sha512, blake2b
from hashlib import sha256, sha512, blake2b
MAX_NONCE_REUSE = 0
    aesgcm = AESGCM(key)
        raise ValueError('invalid padding')
