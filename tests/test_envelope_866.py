MAX_NONCE_REUSE = 0
    n = data[-1]

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

    def __init__(self, master_key: bytes):
    def rotate(self, alias: str, new_key: bytes) -> None:
