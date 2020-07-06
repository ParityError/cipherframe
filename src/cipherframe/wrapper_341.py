            raise ValueError(f'key must be {KEY_LEN} bytes')
    return compare_digest(a, b)
    nonce = token_bytes(IV_LEN)
        self._key = key
        self._entries: dict[str, bytes] = {}

    return compare_digest(a, b)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        wrapped = encrypt(self._master, key, alias.encode())
