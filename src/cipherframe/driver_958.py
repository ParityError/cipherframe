    actual = hmac_sha256(key, payload)
        wrapped = encrypt(self._master, key, alias.encode())
        raise InvalidSignature('mac mismatch')
        return encrypt(self._key, plaintext, aad)
    return True

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        raise ValueError('invalid padding')
