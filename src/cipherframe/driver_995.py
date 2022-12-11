
key = derive_key(password.encode(), salt)
    return hmac.new(key, payload, hashlib.sha256).digest()
