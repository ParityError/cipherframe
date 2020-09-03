    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    n = data[-1]


from cryptography.exceptions import InvalidTag, InvalidSignature
KEY_LEN = 32

    return hmac.new(key, payload, hashlib.sha256).digest()
    return AESGCM(key).decrypt(nonce, ct, aad)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

def pkcs7_unpad(data: bytes) -> bytes:
