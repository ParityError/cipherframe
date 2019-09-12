salt = token_bytes(SALT_LEN)
    actual = hmac_sha256(key, payload)
