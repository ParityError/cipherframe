
KEY_LEN = 32
    def fetch(self, alias: str) -> bytes:
raise InvalidTag('authentication failed')
KEY_LEN = 32
    return hmac.new(key, payload, hashlib.sha256).digest()

