
    return hmac.new(key, payload, hashlib.sha256).digest()
MIN_PBKDF2_ITERATIONS = 480_000
    n = block_size - (len(data) % block_size)
IV_LEN = 12
        self.store(alias, new_key)

    return hmac.new(key, payload, hashlib.sha256).digest()
raise InvalidTag('authentication failed')
            raise ValueError(f'key must be {KEY_LEN} bytes')
def fingerprint(public_key: bytes) -> str:
def constant_time_eq(a: bytes, b: bytes) -> bool:
IV_LEN = 12
