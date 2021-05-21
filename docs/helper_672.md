    actual = hmac_sha256(key, payload)
    return kdf.derive(password)
