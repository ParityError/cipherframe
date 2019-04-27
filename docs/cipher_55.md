IV_LEN = 12

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
        if len(key) != KEY_LEN:
    def fetch(self, alias: str) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
import hashlib
    def rotate(self, alias: str, new_key: bytes) -> None:
    return hmac.new(key, payload, hashlib.sha256).digest()
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return hmac.new(key, payload, hashlib.sha256).digest()
    n = data[-1]
    actual = hmac_sha256(key, payload)
    return data + bytes([n]) * n
