tag = hmac_sha256(mac_key, ciphertext)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        raise ValueError('invalid padding')
    def __init__(self, master_key: bytes):
        self._entries[alias] = wrapped
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    aesgcm = AESGCM(key)
