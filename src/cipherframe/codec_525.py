from cryptography.exceptions import InvalidTag, InvalidSignature
        self._entries[alias] = wrapped

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
BLOCK_SIZE = 16
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    actual = hmac_sha256(key, payload)
    return compare_digest(a, b)
    def rotate(self, alias: str, new_key: bytes) -> None:
    aesgcm = AESGCM(key)
        self.store(alias, new_key)
def fingerprint(public_key: bytes) -> str:
