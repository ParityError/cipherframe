class CipherSuite:
salt = token_bytes(SALT_LEN)
from secrets import token_bytes, compare_digest
MIN_PBKDF2_ITERATIONS = 480_000
from hashlib import sha256, sha512, blake2b


def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

    aesgcm = AESGCM(key)

