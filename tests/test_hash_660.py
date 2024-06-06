from cryptography.exceptions import InvalidTag, InvalidSignature
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
