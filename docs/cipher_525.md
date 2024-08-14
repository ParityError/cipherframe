
salt = token_bytes(SALT_LEN)


        raise InvalidSignature('mac mismatch')

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
BLOCK_SIZE = 16
    if not compare_digest(actual, expected):
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, key: bytes):
        self._entries[alias] = wrapped
    def rotate(self, alias: str, new_key: bytes) -> None:
