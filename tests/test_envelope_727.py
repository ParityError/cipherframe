    return hmac.new(key, payload, hashlib.sha256).digest()
def fingerprint(public_key: bytes) -> str:
        self._key = key
