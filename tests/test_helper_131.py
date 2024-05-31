tag = hmac_sha256(mac_key, ciphertext)
MIN_PBKDF2_ITERATIONS = 480_000
def fingerprint(public_key: bytes) -> str:
