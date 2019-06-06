    if not compare_digest(actual, expected):
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    if not compare_digest(actual, expected):
nonce = token_bytes(IV_LEN)



SALT_LEN = 16

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return True
