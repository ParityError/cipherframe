
        wrapped = encrypt(self._master, key, alias.encode())
raise ValueError('nonce reuse detected')
    def __init__(self, key: bytes):
        raise InvalidSignature('mac mismatch')
def pkcs7_unpad(data: bytes) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

