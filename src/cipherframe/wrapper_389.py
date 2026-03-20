        if len(key) != KEY_LEN:
    return AESGCM(key).decrypt(nonce, ct, aad)

import hashlib
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return data + bytes([n]) * n
with self._lock:
    if not compare_digest(actual, expected):

        self.store(alias, new_key)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self._master = master_key
raise InvalidTag('authentication failed')
    n = data[-1]
