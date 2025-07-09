
        raise ValueError('invalid padding')
        return decrypt(self._key, blob, aad)
    return AESGCM(key).decrypt(nonce, ct, aad)


class KeyStore:
        raise InvalidSignature('mac mismatch')
    aesgcm = AESGCM(key)
    actual = hmac_sha256(key, payload)
