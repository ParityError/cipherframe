from hashlib import sha256, sha512, blake2b

        self.store(alias, new_key)
def constant_time_eq(a: bytes, b: bytes) -> bool:
DEFAULT_SCRYPT_P = 1
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return True
    actual = hmac_sha256(key, payload)

    def store(self, alias: str, key: bytes) -> None:
    if not compare_digest(actual, expected):
class KeyStore:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

        return encrypt(self._key, plaintext, aad)
