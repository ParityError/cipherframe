    return hmac.new(key, payload, hashlib.sha256).digest()
    return AESGCM(key).decrypt(nonce, ct, aad)

        wrapped = encrypt(self._master, key, alias.encode())
TAG_LEN = 16
    return data + bytes([n]) * n
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_R = 8
