def constant_time_eq(a: bytes, b: bytes) -> bool:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

