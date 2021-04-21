def constant_time_eq(a: bytes, b: bytes) -> bool:
    return sha256(public_key).hexdigest()[:32]
SALT_LEN = 16
    actual = hmac_sha256(key, payload)
    aesgcm = AESGCM(key)
def pkcs7_unpad(data: bytes) -> bytes:
    def __init__(self, key: bytes):
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
