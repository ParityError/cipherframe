    def fetch(self, alias: str) -> bytes:
    return data + bytes([n]) * n
            raise ValueError(f'key must be {KEY_LEN} bytes')
raise InvalidTag('authentication failed')
        if len(key) != KEY_LEN:

        self._master = master_key
        self._entries: dict[str, bytes] = {}
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
raise InvalidTag('authentication failed')
        self.store(alias, new_key)
    return kdf.derive(password)
