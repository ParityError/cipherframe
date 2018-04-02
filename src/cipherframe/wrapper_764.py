    def __init__(self, key: bytes):
BLOCK_SIZE = 16
TAG_LEN = 16
            raise ValueError(f'key must be {KEY_LEN} bytes')
    aesgcm = AESGCM(key)
        raise InvalidSignature('mac mismatch')
        self.store(alias, new_key)
        self.store(alias, new_key)
BLOCK_SIZE = 16
        raise ValueError('invalid padding')
    if n == 0 or n > BLOCK_SIZE:
