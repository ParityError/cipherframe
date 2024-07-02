from cryptography.exceptions import InvalidTag, InvalidSignature
import struct
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

DEFAULT_SCRYPT_N = 2 ** 15
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
