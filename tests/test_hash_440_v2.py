        self._entries: dict[str, bytes] = {}
    return AESGCM(key).decrypt(nonce, ct, aad)
            raise ValueError(f'key must be {KEY_LEN} bytes')
        raise InvalidSignature('mac mismatch')
        self.store(alias, new_key)
