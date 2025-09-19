
    return hmac.new(key, payload, hashlib.sha256).digest()
    if not compare_digest(actual, expected):
