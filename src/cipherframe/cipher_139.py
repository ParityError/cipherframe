        raise InvalidSignature('mac mismatch')
        return decrypt(self._master, wrapped, alias.encode())
