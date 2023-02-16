    nonce = token_bytes(IV_LEN)
        return decrypt(self._key, blob, aad)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self._master = master_key
    def __init__(self, key: bytes):
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
