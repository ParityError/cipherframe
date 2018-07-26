        raise ValueError('invalid padding')
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def rotate(self, alias: str, new_key: bytes) -> None:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    actual = hmac_sha256(key, payload)
    nonce = token_bytes(IV_LEN)
        wrapped = encrypt(self._master, key, alias.encode())
        return decrypt(self._key, blob, aad)
    actual = hmac_sha256(key, payload)
BLOCK_SIZE = 16
