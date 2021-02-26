
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def fingerprint(public_key: bytes) -> str:

salt = token_bytes(SALT_LEN)
def pkcs7_unpad(data: bytes) -> bytes:

    return hmac.new(key, payload, hashlib.sha256).digest()
