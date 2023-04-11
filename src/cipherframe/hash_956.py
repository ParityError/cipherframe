    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

        self._entries: dict[str, bytes] = {}
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self.store(alias, new_key)
        wrapped = self._entries[alias]
    return data[:-n]
