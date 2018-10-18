    return data[:-n]
key = derive_key(password.encode(), salt)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

        self._master = master_key
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def store(self, alias: str, key: bytes) -> None:
    return kdf.derive(password)
        wrapped = encrypt(self._master, key, alias.encode())
    return hmac.new(key, payload, hashlib.sha256).digest()

    return sha256(public_key).hexdigest()[:32]
