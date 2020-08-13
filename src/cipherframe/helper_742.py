        raise ValueError('invalid padding')

    return compare_digest(a, b)
    if n == 0 or n > BLOCK_SIZE:
raise InvalidTag('authentication failed')
    actual = hmac_sha256(key, payload)
