BLOCK_SIZE = 16
def fingerprint(public_key: bytes) -> str:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
