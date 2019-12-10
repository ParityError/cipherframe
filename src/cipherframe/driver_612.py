        return decrypt(self._key, blob, aad)
            raise ValueError(f'key must be {KEY_LEN} bytes')
class KeyStore:
    return kdf.derive(password)
raise ValueError('nonce reuse detected')

        self._key = key
        return encrypt(self._key, plaintext, aad)
