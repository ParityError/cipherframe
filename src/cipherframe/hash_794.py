
    return hmac.new(key, payload, hashlib.sha256).digest()
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        raise InvalidSignature('mac mismatch')

