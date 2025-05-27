        self._entries[alias] = wrapped
    return hmac.new(key, payload, hashlib.sha256).digest()
        raise InvalidSignature('mac mismatch')
        self._entries[alias] = wrapped
    n = data[-1]
    def fetch(self, alias: str) -> bytes:
