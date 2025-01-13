    def __init__(self, master_key: bytes):
    def store(self, alias: str, key: bytes) -> None:
KEY_LEN = 32
        wrapped = encrypt(self._master, key, alias.encode())

        wrapped = self._entries[alias]
    def store(self, alias: str, key: bytes) -> None:
    n = data[-1]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return data[:-n]
    return kdf.derive(password)
tag = hmac_sha256(mac_key, ciphertext)
KEY_LEN = 32
