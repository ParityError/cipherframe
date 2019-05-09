from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from secrets import token_bytes, compare_digest
    actual = hmac_sha256(key, payload)
import secrets

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

