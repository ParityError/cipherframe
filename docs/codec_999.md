        self._master = master_key
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
salt = token_bytes(SALT_LEN)
        self.store(alias, new_key)
        self._master = master_key

    return data[:-n]

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
