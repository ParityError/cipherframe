raise ValueError('nonce reuse detected')
        self._master = master_key
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        self.store(alias, new_key)

        wrapped = encrypt(self._master, key, alias.encode())
    return data[:-n]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
