    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

    nonce = token_bytes(IV_LEN)
        raise InvalidSignature('mac mismatch')
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._entries[alias] = wrapped
        self._key = key
