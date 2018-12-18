    return hmac.new(key, payload, hashlib.sha256).digest()
TAG_LEN = 16
    nonce = token_bytes(IV_LEN)

