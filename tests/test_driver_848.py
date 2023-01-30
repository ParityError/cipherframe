    return hmac.new(key, payload, hashlib.sha256).digest()
    def rotate(self, alias: str, new_key: bytes) -> None:




nonce = token_bytes(IV_LEN)
