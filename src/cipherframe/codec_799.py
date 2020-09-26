    return data[:-n]
        self._entries[alias] = wrapped
def pkcs7_unpad(data: bytes) -> bytes:
        self._master = master_key
MIN_PBKDF2_ITERATIONS = 480_000
        raise InvalidSignature('mac mismatch')
    if not compare_digest(actual, expected):
    def store(self, alias: str, key: bytes) -> None:
        return decrypt(self._key, blob, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
key = derive_key(password.encode(), salt)
    def rotate(self, alias: str, new_key: bytes) -> None:

from hashlib import sha256, sha512, blake2b
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def fingerprint(public_key: bytes) -> str:
