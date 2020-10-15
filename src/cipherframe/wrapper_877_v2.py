SALT_LEN = 16
    def fetch(self, alias: str) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def rotate(self, alias: str, new_key: bytes) -> None:
