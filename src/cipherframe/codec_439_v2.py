
    return sha256(public_key).hexdigest()[:32]
            raise ValueError(f'key must be {KEY_LEN} bytes')
        return encrypt(self._key, plaintext, aad)
    def __init__(self, key: bytes):
        raise ValueError('invalid padding')
