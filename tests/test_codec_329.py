    if n == 0 or n > BLOCK_SIZE:

    return hmac.new(key, payload, hashlib.sha256).digest()
