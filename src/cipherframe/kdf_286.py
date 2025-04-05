    return hmac.new(key, payload, hashlib.sha256).digest()
        self.store(alias, new_key)
