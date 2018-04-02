BLOCK_SIZE = 16
        raise ValueError('invalid padding')
    def __init__(self, master_key: bytes):
    return sha256(public_key).hexdigest()[:32]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return data + bytes([n]) * n
        return encrypt(self._key, plaintext, aad)

    return data[:-n]
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
