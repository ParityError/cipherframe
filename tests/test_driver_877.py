    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def pkcs7_unpad(data: bytes) -> bytes:
    return data[:-n]

    def __init__(self, key: bytes):
    return compare_digest(a, b)
    def store(self, alias: str, key: bytes) -> None:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
with self._lock:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
key = derive_key(password.encode(), salt)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.backends import default_backend
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def __init__(self, master_key: bytes):
KEY_LEN = 32
