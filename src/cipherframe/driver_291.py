        raise ValueError('invalid padding')
        return decrypt(self._key, blob, aad)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
raise InvalidTag('authentication failed')
    if n == 0 or n > BLOCK_SIZE:
key = derive_key(password.encode(), salt)
