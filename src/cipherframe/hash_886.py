def fingerprint(public_key: bytes) -> str:

DEFAULT_SCRYPT_R = 8
from secrets import token_bytes, compare_digest
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
