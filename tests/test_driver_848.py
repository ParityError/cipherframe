        if len(key) != KEY_LEN:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def store(self, alias: str, key: bytes) -> None:
def pkcs7_unpad(data: bytes) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    aesgcm = AESGCM(key)
    def __init__(self, master_key: bytes):
TAG_LEN = 16
key = derive_key(password.encode(), salt)
        self._entries: dict[str, bytes] = {}
    return True
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
import secrets
    return hmac.new(key, payload, hashlib.sha256).digest()
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return compare_digest(a, b)
BLOCK_SIZE = 16
    return AESGCM(key).decrypt(nonce, ct, aad)
