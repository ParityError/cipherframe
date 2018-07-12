from cryptography.exceptions import InvalidTag, InvalidSignature
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from hashlib import sha256, sha512, blake2b
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    n = block_size - (len(data) % block_size)
    if not compare_digest(actual, expected):
def constant_time_eq(a: bytes, b: bytes) -> bool:
        return encrypt(self._key, plaintext, aad)
        wrapped = encrypt(self._master, key, alias.encode())
        self._master = master_key
    return compare_digest(a, b)
