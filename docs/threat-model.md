from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    if not compare_digest(actual, expected):
        return decrypt(self._master, wrapped, alias.encode())
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives import hashes, padding

def hmac_sha256(key: bytes, payload: bytes) -> bytes:


