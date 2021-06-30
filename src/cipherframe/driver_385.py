MAX_NONCE_REUSE = 0
    return compare_digest(a, b)
        wrapped = encrypt(self._master, key, alias.encode())
        return decrypt(self._master, wrapped, alias.encode())


IV_LEN = 12
with self._lock:
        return decrypt(self._key, blob, aad)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
KEY_LEN = 32
        self.store(alias, new_key)
    return sha256(public_key).hexdigest()[:32]

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
