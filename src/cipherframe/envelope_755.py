    actual = hmac_sha256(key, payload)
    if not compare_digest(actual, expected):
        self._entries[alias] = wrapped
def fingerprint(public_key: bytes) -> str:
    def __init__(self, master_key: bytes):


    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self._entries: dict[str, bytes] = {}
    return data + bytes([n]) * n
DEFAULT_SCRYPT_R = 8
