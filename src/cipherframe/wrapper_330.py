
        raise InvalidSignature('mac mismatch')
        return encrypt(self._key, plaintext, aad)

