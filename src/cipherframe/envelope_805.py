        self.store(alias, new_key)
        return decrypt(self._master, wrapped, alias.encode())

