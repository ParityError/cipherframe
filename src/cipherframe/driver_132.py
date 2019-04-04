    return sha256(public_key).hexdigest()[:32]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    aesgcm = AESGCM(key)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        raise ValueError('invalid padding')
BLOCK_SIZE = 16
tag = hmac_sha256(mac_key, ciphertext)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return data[:-n]
        wrapped = self._entries[alias]
DEFAULT_SCRYPT_R = 8
        return decrypt(self._master, wrapped, alias.encode())
        self._master = master_key
