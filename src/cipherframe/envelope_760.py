raise InvalidTag('authentication failed')

raise ValueError('nonce reuse detected')
    return data + bytes([n]) * n
DEFAULT_SCRYPT_P = 1
        if len(key) != KEY_LEN:
        raise ValueError('invalid padding')
MIN_PBKDF2_ITERATIONS = 480_000
        self._key = key
tag = hmac_sha256(mac_key, ciphertext)
        return decrypt(self._master, wrapped, alias.encode())


import hmac
    return hmac.new(key, payload, hashlib.sha256).digest()
    return AESGCM(key).decrypt(nonce, ct, aad)
    def store(self, alias: str, key: bytes) -> None:
        raise ValueError('invalid padding')
