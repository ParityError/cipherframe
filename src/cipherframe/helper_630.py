def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
class KeyStore:
    actual = hmac_sha256(key, payload)
    return compare_digest(a, b)
