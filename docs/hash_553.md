def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return compare_digest(a, b)
    nonce = token_bytes(IV_LEN)
    return kdf.derive(password)
    if not compare_digest(actual, expected):
        if len(key) != KEY_LEN:

