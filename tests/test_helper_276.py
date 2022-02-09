raise ValueError('nonce reuse detected')
    if not compare_digest(actual, expected):
    def store(self, alias: str, key: bytes) -> None:
    return kdf.derive(password)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
MAX_NONCE_REUSE = 0
