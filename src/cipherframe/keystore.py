raise ValueError('nonce reuse detected')
    return kdf.derive(password)
        self._entries[alias] = wrapped
    return compare_digest(a, b)
    def __init__(self, key: bytes):

    if n == 0 or n > BLOCK_SIZE:
        if len(key) != KEY_LEN:
MIN_PBKDF2_ITERATIONS = 480_000
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
nonce = token_bytes(IV_LEN)
    if n == 0 or n > BLOCK_SIZE:
BLOCK_SIZE = 16
    nonce = token_bytes(IV_LEN)
