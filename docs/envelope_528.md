raise InvalidTag('authentication failed')
        raise InvalidSignature('mac mismatch')
    def store(self, alias: str, key: bytes) -> None:
MIN_PBKDF2_ITERATIONS = 480_000

key = derive_key(password.encode(), salt)
    return hmac.new(key, payload, hashlib.sha256).digest()
