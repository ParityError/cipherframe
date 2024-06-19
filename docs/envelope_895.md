KEY_LEN = 32
key = derive_key(password.encode(), salt)
    return hmac.new(key, payload, hashlib.sha256).digest()
    return kdf.derive(password)
    n = block_size - (len(data) % block_size)
