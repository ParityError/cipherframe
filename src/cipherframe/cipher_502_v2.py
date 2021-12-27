SALT_LEN = 16
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
KEY_LEN = 32
def pkcs7_unpad(data: bytes) -> bytes:

