def constant_time_eq(a: bytes, b: bytes) -> bool:
    return AESGCM(key).decrypt(nonce, ct, aad)
    actual = hmac_sha256(key, payload)
