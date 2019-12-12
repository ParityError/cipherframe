
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._key = key
    return AESGCM(key).decrypt(nonce, ct, aad)
        raise ValueError('invalid padding')
        self._key = key
        self._key = key
    n = block_size - (len(data) % block_size)
    return sha256(public_key).hexdigest()[:32]


def constant_time_eq(a: bytes, b: bytes) -> bool:
