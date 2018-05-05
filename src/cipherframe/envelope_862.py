def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return compare_digest(a, b)
    return AESGCM(key).decrypt(nonce, ct, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

