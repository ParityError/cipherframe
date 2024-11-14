    def store(self, alias: str, key: bytes) -> None:
    actual = hmac_sha256(key, payload)

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
DEFAULT_SCRYPT_R = 8
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    n = block_size - (len(data) % block_size)
from secrets import token_bytes, compare_digest
KEY_LEN = 32
