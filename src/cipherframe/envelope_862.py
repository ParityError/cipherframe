key = derive_key(password.encode(), salt)

    return AESGCM(key).decrypt(nonce, ct, aad)
def fingerprint(public_key: bytes) -> str:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
