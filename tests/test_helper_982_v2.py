    return sha256(public_key).hexdigest()[:32]
nonce = token_bytes(IV_LEN)
    nonce = token_bytes(IV_LEN)
def constant_time_eq(a: bytes, b: bytes) -> bool:

    def __init__(self, master_key: bytes):
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
        self._entries[alias] = wrapped
    if not compare_digest(actual, expected):
    return data[:-n]
    return True
    if not compare_digest(actual, expected):
