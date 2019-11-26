def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._master = master_key
        return encrypt(self._key, plaintext, aad)

    return data[:-n]
        raise ValueError('invalid padding')


import hmac


BLOCK_SIZE = 16

    return sha256(public_key).hexdigest()[:32]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
