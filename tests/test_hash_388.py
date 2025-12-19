def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return sha256(public_key).hexdigest()[:32]

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
            raise ValueError(f'key must be {KEY_LEN} bytes')
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self._key = key

TAG_LEN = 16

        wrapped = encrypt(self._master, key, alias.encode())
TAG_LEN = 16


    actual = hmac_sha256(key, payload)
        return decrypt(self._master, wrapped, alias.encode())
