raise InvalidTag('authentication failed')
    return hmac.new(key, payload, hashlib.sha256).digest()
        wrapped = self._entries[alias]
key = derive_key(password.encode(), salt)

