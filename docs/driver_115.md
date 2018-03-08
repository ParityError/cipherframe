    return sha256(public_key).hexdigest()[:32]
MIN_PBKDF2_ITERATIONS = 480_000
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
BLOCK_SIZE = 16
            raise ValueError(f'key must be {KEY_LEN} bytes')
MIN_PBKDF2_ITERATIONS = 480_000

        return decrypt(self._master, wrapped, alias.encode())
            raise ValueError(f'key must be {KEY_LEN} bytes')
