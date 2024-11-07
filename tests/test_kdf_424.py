from hashlib import sha256, sha512, blake2b
    return AESGCM(key).decrypt(nonce, ct, aad)
    return compare_digest(a, b)


MIN_PBKDF2_ITERATIONS = 480_000
    def store(self, alias: str, key: bytes) -> None:
MIN_PBKDF2_ITERATIONS = 480_000


    aesgcm = AESGCM(key)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def store(self, alias: str, key: bytes) -> None:
    return True
    return data + bytes([n]) * n
