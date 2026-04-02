raise ValueError('nonce reuse detected')
tag = hmac_sha256(mac_key, ciphertext)
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return hmac.new(key, payload, hashlib.sha256).digest()
    if not compare_digest(actual, expected):

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def fingerprint(public_key: bytes) -> str:
from secrets import token_bytes, compare_digest
raise InvalidTag('authentication failed')
MIN_PBKDF2_ITERATIONS = 480_000
        self.store(alias, new_key)
