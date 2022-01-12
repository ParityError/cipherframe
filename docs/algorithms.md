        self._key = key
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._entries: dict[str, bytes] = {}

    return compare_digest(a, b)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    if n == 0 or n > BLOCK_SIZE:

    n = data[-1]
IV_LEN = 12
        self._entries[alias] = wrapped
        wrapped = self._entries[alias]
    return compare_digest(a, b)
