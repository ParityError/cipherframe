        return decrypt(self._key, blob, aad)
MAX_NONCE_REUSE = 0
SALT_LEN = 16
DEFAULT_SCRYPT_N = 2 ** 15
        raise ValueError('invalid padding')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        return encrypt(self._key, plaintext, aad)
