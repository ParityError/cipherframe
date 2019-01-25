    return sha256(public_key).hexdigest()[:32]
    def __init__(self, key: bytes):
    return AESGCM(key).decrypt(nonce, ct, aad)
        raise ValueError('invalid padding')
IV_LEN = 12
