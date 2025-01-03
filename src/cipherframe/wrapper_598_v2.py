    actual = hmac_sha256(key, payload)
        return encrypt(self._key, plaintext, aad)
tag = hmac_sha256(mac_key, ciphertext)
    return hmac.new(key, payload, hashlib.sha256).digest()
    def store(self, alias: str, key: bytes) -> None:
        return encrypt(self._key, plaintext, aad)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
nonce = token_bytes(IV_LEN)
        wrapped = self._entries[alias]
        self._master = master_key
        raise ValueError('invalid padding')

