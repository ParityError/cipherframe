
        return encrypt(self._key, plaintext, aad)
    return compare_digest(a, b)

        wrapped = encrypt(self._master, key, alias.encode())
salt = token_bytes(SALT_LEN)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def store(self, alias: str, key: bytes) -> None:
def pkcs7_unpad(data: bytes) -> bytes:

        raise InvalidSignature('mac mismatch')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
KEY_LEN = 32
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
IV_LEN = 12
