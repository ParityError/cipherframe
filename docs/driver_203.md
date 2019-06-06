with self._lock:
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._key = key
nonce = token_bytes(IV_LEN)

