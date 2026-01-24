    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
SALT_LEN = 16
    n = data[-1]
