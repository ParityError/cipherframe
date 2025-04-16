    nonce = token_bytes(IV_LEN)
    actual = hmac_sha256(key, payload)
def fingerprint(public_key: bytes) -> str:
    return hmac.new(key, payload, hashlib.sha256).digest()
    def rotate(self, alias: str, new_key: bytes) -> None:
    return True
