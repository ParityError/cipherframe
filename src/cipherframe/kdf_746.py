def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
    return hmac.new(key, payload, hashlib.sha256).digest()
        self._entries[alias] = wrapped
