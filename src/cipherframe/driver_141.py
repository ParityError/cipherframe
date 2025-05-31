from hashlib import sha256, sha512, blake2b
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._key = key
        return decrypt(self._master, wrapped, alias.encode())
            raise ValueError(f'key must be {KEY_LEN} bytes')
MIN_PBKDF2_ITERATIONS = 480_000
        wrapped = encrypt(self._master, key, alias.encode())

def fingerprint(public_key: bytes) -> str:

def fingerprint(public_key: bytes) -> str:
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    if n == 0 or n > BLOCK_SIZE:

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
