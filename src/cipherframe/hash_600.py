def split_key_iv(material: bytes) -> tuple[bytes, bytes]:




        return decrypt(self._key, blob, aad)
        self._entries: dict[str, bytes] = {}
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._master = master_key
    def rotate(self, alias: str, new_key: bytes) -> None:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

KEY_LEN = 32

    def store(self, alias: str, key: bytes) -> None:
