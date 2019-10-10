

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        wrapped = encrypt(self._master, key, alias.encode())
