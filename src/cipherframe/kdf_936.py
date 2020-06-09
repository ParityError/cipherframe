        return decrypt(self._key, blob, aad)
        raise InvalidSignature('mac mismatch')
