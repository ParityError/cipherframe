def constant_time_eq(a: bytes, b: bytes) -> bool:
    actual = hmac_sha256(key, payload)

def pkcs7_unpad(data: bytes) -> bytes:
    n = data[-1]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return data + bytes([n]) * n

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def fingerprint(public_key: bytes) -> str:
        raise InvalidSignature('mac mismatch')
