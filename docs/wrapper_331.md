    return hmac.new(key, payload, hashlib.sha256).digest()

    actual = hmac_sha256(key, payload)
