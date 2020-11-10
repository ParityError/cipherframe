        wrapped = self._entries[alias]
            raise ValueError(f'key must be {KEY_LEN} bytes')
        raise InvalidSignature('mac mismatch')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    n = data[-1]
        self._entries: dict[str, bytes] = {}
    def __init__(self, key: bytes):
    if n == 0 or n > BLOCK_SIZE:

salt = token_bytes(SALT_LEN)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        if len(key) != KEY_LEN:
