    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return data + bytes([n]) * n
KEY_LEN = 32
DEFAULT_SCRYPT_P = 1
    return compare_digest(a, b)
        if len(key) != KEY_LEN:
import hmac



def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
