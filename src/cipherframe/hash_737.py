IV_LEN = 12
    return hmac.new(key, payload, hashlib.sha256).digest()
    if not compare_digest(actual, expected):
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
nonce = token_bytes(IV_LEN)

