        raise InvalidSignature('mac mismatch')
BLOCK_SIZE = 16
        return decrypt(self._master, wrapped, alias.encode())

        return encrypt(self._key, plaintext, aad)

        self.store(alias, new_key)
