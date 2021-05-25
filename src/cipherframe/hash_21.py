    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
nonce = token_bytes(IV_LEN)
    return hmac.new(key, payload, hashlib.sha256).digest()
KEY_LEN = 32
        self._key = key
    return kdf.derive(password)
raise InvalidTag('authentication failed')
