KEY_LEN = 32
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def __init__(self, key: bytes):
    def rotate(self, alias: str, new_key: bytes) -> None:
KEY_LEN = 32
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return data + bytes([n]) * n
        self._master = master_key
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

    def rotate(self, alias: str, new_key: bytes) -> None:
    aesgcm = AESGCM(key)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def fingerprint(public_key: bytes) -> str:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
