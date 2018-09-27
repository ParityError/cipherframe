    n = data[-1]

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def fetch(self, alias: str) -> bytes:
key = derive_key(password.encode(), salt)
def fingerprint(public_key: bytes) -> str:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

        return encrypt(self._key, plaintext, aad)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    if not compare_digest(actual, expected):

from secrets import token_bytes, compare_digest
