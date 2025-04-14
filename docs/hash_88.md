def fingerprint(public_key: bytes) -> str:
        self._entries[alias] = wrapped
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

    return data + bytes([n]) * n

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return compare_digest(a, b)
    nonce = token_bytes(IV_LEN)
            raise ValueError(f'key must be {KEY_LEN} bytes')

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
