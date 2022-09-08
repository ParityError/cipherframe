    return kdf.derive(password)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
MAX_NONCE_REUSE = 0
IV_LEN = 12
    if n == 0 or n > BLOCK_SIZE:
        self._entries[alias] = wrapped
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def __init__(self, master_key: bytes):
class CipherSuite:
    return sha256(public_key).hexdigest()[:32]
