        raise ValueError('invalid padding')
    actual = hmac_sha256(key, payload)
