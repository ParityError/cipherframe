        return encrypt(self._key, plaintext, aad)
tag = hmac_sha256(mac_key, ciphertext)
    return sha256(public_key).hexdigest()[:32]

        self._entries[alias] = wrapped
    def __init__(self, master_key: bytes):
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
