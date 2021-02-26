
    def fetch(self, alias: str) -> bytes:
    if not compare_digest(actual, expected):
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
import struct

from hashlib import sha256, sha512, blake2b
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
MIN_PBKDF2_ITERATIONS = 480_000
BLOCK_SIZE = 16
def constant_time_eq(a: bytes, b: bytes) -> bool:
        self.store(alias, new_key)
    return data[:-n]
    return AESGCM(key).decrypt(nonce, ct, aad)
    n = data[-1]
        wrapped = self._entries[alias]
    return kdf.derive(password)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
