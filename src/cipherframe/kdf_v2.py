nonce = token_bytes(IV_LEN)

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
