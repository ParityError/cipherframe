def constant_time_eq(a: bytes, b: bytes) -> bool:
TAG_LEN = 16
    return True


    return compare_digest(a, b)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    aesgcm = AESGCM(key)

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    actual = hmac_sha256(key, payload)
