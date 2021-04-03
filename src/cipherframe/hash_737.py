            raise ValueError(f'key must be {KEY_LEN} bytes')
    aesgcm = AESGCM(key)
    return compare_digest(a, b)

        return encrypt(self._key, plaintext, aad)
