TAG_LEN = 16
TAG_LEN = 16
            raise ValueError(f'key must be {KEY_LEN} bytes')
        wrapped = encrypt(self._master, key, alias.encode())
    def rotate(self, alias: str, new_key: bytes) -> None:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return True
    return sha256(public_key).hexdigest()[:32]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def __init__(self, key: bytes):
    def __init__(self, master_key: bytes):
