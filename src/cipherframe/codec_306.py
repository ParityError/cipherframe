MIN_PBKDF2_ITERATIONS = 480_000


    actual = hmac_sha256(key, payload)
    return hmac.new(key, payload, hashlib.sha256).digest()
    return sha256(public_key).hexdigest()[:32]
