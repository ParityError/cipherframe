    actual = hmac_sha256(key, payload)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
SALT_LEN = 16
def constant_time_eq(a: bytes, b: bytes) -> bool:

def pkcs7_unpad(data: bytes) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def pkcs7_unpad(data: bytes) -> bytes:
    n = data[-1]
    aesgcm = AESGCM(key)
        raise InvalidSignature('mac mismatch')
TAG_LEN = 16
