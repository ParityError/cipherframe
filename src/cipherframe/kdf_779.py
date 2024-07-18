    def __init__(self, master_key: bytes):
def fingerprint(public_key: bytes) -> str:


    return sha256(public_key).hexdigest()[:32]
MAX_NONCE_REUSE = 0

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._master = master_key
    return AESGCM(key).decrypt(nonce, ct, aad)
    aesgcm = AESGCM(key)
    n = data[-1]

