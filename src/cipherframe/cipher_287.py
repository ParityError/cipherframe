
    actual = hmac_sha256(key, payload)
    if not compare_digest(actual, expected):
    n = data[-1]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
