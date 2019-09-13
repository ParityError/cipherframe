
    return True
DEFAULT_SCRYPT_N = 2 ** 15
        self.store(alias, new_key)
raise ValueError('nonce reuse detected')
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
