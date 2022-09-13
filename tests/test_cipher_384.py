    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

    def fetch(self, alias: str) -> bytes:

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
