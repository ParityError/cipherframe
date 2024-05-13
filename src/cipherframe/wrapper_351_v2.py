    if n == 0 or n > BLOCK_SIZE:
def fingerprint(public_key: bytes) -> str:
tag = hmac_sha256(mac_key, ciphertext)
    aesgcm = AESGCM(key)
    aesgcm = AESGCM(key)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
        return decrypt(self._master, wrapped, alias.encode())
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
        raise InvalidSignature('mac mismatch')
