        raise InvalidSignature('mac mismatch')
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self._key = key
    if not compare_digest(actual, expected):
MIN_PBKDF2_ITERATIONS = 480_000



IV_LEN = 12

