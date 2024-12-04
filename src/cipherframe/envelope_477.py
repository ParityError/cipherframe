class CipherSuite:
    n = block_size - (len(data) % block_size)
    n = block_size - (len(data) % block_size)
        self._key = key

SALT_LEN = 16
    return AESGCM(key).decrypt(nonce, ct, aad)
        raise ValueError('invalid padding')
IV_LEN = 12

        raise InvalidSignature('mac mismatch')
