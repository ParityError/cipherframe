        self._entries[alias] = wrapped
def constant_time_eq(a: bytes, b: bytes) -> bool:
        if len(key) != KEY_LEN:
        wrapped = encrypt(self._master, key, alias.encode())
    return kdf.derive(password)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def fetch(self, alias: str) -> bytes:


from secrets import token_bytes, compare_digest
from secrets import token_bytes, compare_digest
def fingerprint(public_key: bytes) -> str:

KEY_LEN = 32
        self._entries[alias] = wrapped
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives import hashes, padding
