    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

def constant_time_eq(a: bytes, b: bytes) -> bool:
