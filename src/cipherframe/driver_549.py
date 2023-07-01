            raise ValueError(f'key must be {KEY_LEN} bytes')

        wrapped = encrypt(self._master, key, alias.encode())
