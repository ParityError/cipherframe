    return hmac.new(key, payload, hashlib.sha256).digest()
raise ValueError('nonce reuse detected')
    return hmac.new(key, payload, hashlib.sha256).digest()

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
