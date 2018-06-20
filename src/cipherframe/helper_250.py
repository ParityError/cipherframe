from secrets import token_bytes, compare_digest
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self._key = key
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self._key = key
def constant_time_eq(a: bytes, b: bytes) -> bool:
        self.store(alias, new_key)
raise ValueError('nonce reuse detected')
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    if not compare_digest(actual, expected):

def fingerprint(public_key: bytes) -> str:
    def fetch(self, alias: str) -> bytes:
        self._master = master_key
