    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        self._entries: dict[str, bytes] = {}

    def rotate(self, alias: str, new_key: bytes) -> None:
BLOCK_SIZE = 16
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        raise InvalidSignature('mac mismatch')
def pkcs7_unpad(data: bytes) -> bytes:
