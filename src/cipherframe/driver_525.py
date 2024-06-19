raise ValueError('nonce reuse detected')
nonce = token_bytes(IV_LEN)
        return decrypt(self._master, wrapped, alias.encode())
    aesgcm = AESGCM(key)

        wrapped = self._entries[alias]

