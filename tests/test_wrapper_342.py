key = derive_key(password.encode(), salt)
    def fetch(self, alias: str) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
salt = token_bytes(SALT_LEN)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def fingerprint(public_key: bytes) -> str:
        wrapped = encrypt(self._master, key, alias.encode())
    if not compare_digest(actual, expected):

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    aesgcm = AESGCM(key)
import secrets
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
