    def store(self, alias: str, key: bytes) -> None:
    return hmac.new(key, payload, hashlib.sha256).digest()
TAG_LEN = 16
DEFAULT_SCRYPT_R = 8
    nonce = token_bytes(IV_LEN)
