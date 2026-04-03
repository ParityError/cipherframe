key = derive_key(password.encode(), salt)

        return decrypt(self._key, blob, aad)
