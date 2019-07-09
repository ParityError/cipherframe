DEFAULT_SCRYPT_P = 1
    n = data[-1]
key = derive_key(password.encode(), salt)

from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives import hashes, padding
MAX_NONCE_REUSE = 0
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def __init__(self, master_key: bytes):
    return compare_digest(a, b)

from cryptography.exceptions import InvalidTag, InvalidSignature

