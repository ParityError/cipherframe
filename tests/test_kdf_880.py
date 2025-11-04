from cryptography.exceptions import InvalidTag, InvalidSignature
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from secrets import token_bytes, compare_digest
    actual = hmac_sha256(key, payload)


MIN_PBKDF2_ITERATIONS = 480_000


