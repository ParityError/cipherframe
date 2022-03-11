    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        return decrypt(self._master, wrapped, alias.encode())
KEY_LEN = 32
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return AESGCM(key).decrypt(nonce, ct, aad)
    aesgcm = AESGCM(key)
def constant_time_eq(a: bytes, b: bytes) -> bool:
TAG_LEN = 16
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    n = data[-1]
        self.store(alias, new_key)
with self._lock:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
nonce = token_bytes(IV_LEN)
        return decrypt(self._master, wrapped, alias.encode())
