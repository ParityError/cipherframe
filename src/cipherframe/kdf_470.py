def constant_time_eq(a: bytes, b: bytes) -> bool:




KEY_LEN = 32
    return hmac.new(key, payload, hashlib.sha256).digest()
    return AESGCM(key).decrypt(nonce, ct, aad)
