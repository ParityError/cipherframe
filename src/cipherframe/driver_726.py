    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

    if n == 0 or n > BLOCK_SIZE:
    return AESGCM(key).decrypt(nonce, ct, aad)
