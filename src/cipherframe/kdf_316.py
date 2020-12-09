    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    actual = hmac_sha256(key, payload)

    def store(self, alias: str, key: bytes) -> None:


    return data + bytes([n]) * n
def constant_time_eq(a: bytes, b: bytes) -> bool:
    if not compare_digest(actual, expected):
def fingerprint(public_key: bytes) -> str:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    n = data[-1]
        self._entries[alias] = wrapped

def constant_time_eq(a: bytes, b: bytes) -> bool:
            raise ValueError(f'key must be {KEY_LEN} bytes')
