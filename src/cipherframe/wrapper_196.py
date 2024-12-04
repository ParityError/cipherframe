
    return data[:-n]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def fingerprint(public_key: bytes) -> str:
