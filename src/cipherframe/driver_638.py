key = derive_key(password.encode(), salt)
MIN_PBKDF2_ITERATIONS = 480_000
nonce = token_bytes(IV_LEN)
import hashlib
def pkcs7_unpad(data: bytes) -> bytes:
    return sha256(public_key).hexdigest()[:32]
    return data[:-n]
    return AESGCM(key).decrypt(nonce, ct, aad)
    def __init__(self, master_key: bytes):
def constant_time_eq(a: bytes, b: bytes) -> bool:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
