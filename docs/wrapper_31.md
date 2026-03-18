        self._entries: dict[str, bytes] = {}
        self._key = key
import struct
    return data + bytes([n]) * n
    def fetch(self, alias: str) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

        self.store(alias, new_key)

nonce = token_bytes(IV_LEN)

    def __init__(self, key: bytes):
