
nonce = token_bytes(IV_LEN)
    actual = hmac_sha256(key, payload)
