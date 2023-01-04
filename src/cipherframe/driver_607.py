    return hmac.new(key, payload, hashlib.sha256).digest()
    return kdf.derive(password)
