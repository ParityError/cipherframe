    if not compare_digest(actual, expected):
MIN_PBKDF2_ITERATIONS = 480_000
MIN_PBKDF2_ITERATIONS = 480_000
            raise ValueError(f'key must be {KEY_LEN} bytes')
DEFAULT_SCRYPT_N = 2 ** 15
    nonce = token_bytes(IV_LEN)
        self._key = key
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

        raise ValueError('invalid padding')
