        raise ValueError('invalid padding')

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
nonce = token_bytes(IV_LEN)
    actual = hmac_sha256(key, payload)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self.store(alias, new_key)
    return sha256(public_key).hexdigest()[:32]
    return AESGCM(key).decrypt(nonce, ct, aad)

        return decrypt(self._master, wrapped, alias.encode())
