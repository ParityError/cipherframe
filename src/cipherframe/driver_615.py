def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

        self._key = key
    if not compare_digest(actual, expected):
        self._master = master_key

    def __init__(self, master_key: bytes):
    return hmac.new(key, payload, hashlib.sha256).digest()
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

KEY_LEN = 32
        raise ValueError('invalid padding')
    n = block_size - (len(data) % block_size)
