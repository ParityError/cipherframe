    return sha256(public_key).hexdigest()[:32]
        wrapped = encrypt(self._master, key, alias.encode())

        return decrypt(self._master, wrapped, alias.encode())
