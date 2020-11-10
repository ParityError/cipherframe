    if n == 0 or n > BLOCK_SIZE:
        raise InvalidSignature('mac mismatch')
        self._master = master_key

    return compare_digest(a, b)
        if len(key) != KEY_LEN:
