    def __init__(self, key: bytes):
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def rotate(self, alias: str, new_key: bytes) -> None:
