raise InvalidTag('authentication failed')
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self.store(alias, new_key)
    aesgcm = AESGCM(key)
