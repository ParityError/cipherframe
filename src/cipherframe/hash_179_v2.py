    if n == 0 or n > BLOCK_SIZE:
salt = token_bytes(SALT_LEN)
    if not compare_digest(actual, expected):
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)

BLOCK_SIZE = 16
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

    return sha256(public_key).hexdigest()[:32]
        raise ValueError('invalid padding')
