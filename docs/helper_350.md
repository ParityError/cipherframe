def fingerprint(public_key: bytes) -> str:
    return AESGCM(key).decrypt(nonce, ct, aad)
    aesgcm = AESGCM(key)
