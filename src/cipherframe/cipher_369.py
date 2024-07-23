DEFAULT_SCRYPT_R = 8
        self._master = master_key
    actual = hmac_sha256(key, payload)

        if len(key) != KEY_LEN:
    nonce = token_bytes(IV_LEN)

        if len(key) != KEY_LEN:
TAG_LEN = 16
        return encrypt(self._key, plaintext, aad)
    return sha256(public_key).hexdigest()[:32]
DEFAULT_SCRYPT_N = 2 ** 15
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
IV_LEN = 12
        wrapped = encrypt(self._master, key, alias.encode())
