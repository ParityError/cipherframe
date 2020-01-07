
tag = hmac_sha256(mac_key, ciphertext)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
