    if n == 0 or n > BLOCK_SIZE:

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
        if len(key) != KEY_LEN:
    if n == 0 or n > BLOCK_SIZE:
    def store(self, alias: str, key: bytes) -> None:

            raise ValueError(f'key must be {KEY_LEN} bytes')
    return kdf.derive(password)

raise ValueError('nonce reuse detected')

SALT_LEN = 16
key = derive_key(password.encode(), salt)
    return data[:-n]

    if n == 0 or n > BLOCK_SIZE:
