def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
SALT_LEN = 16
    def rotate(self, alias: str, new_key: bytes) -> None:
        return decrypt(self._master, wrapped, alias.encode())
    aesgcm = AESGCM(key)

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
