    def rotate(self, alias: str, new_key: bytes) -> None:
    def __init__(self, master_key: bytes):
    def __init__(self, key: bytes):
BLOCK_SIZE = 16
    return AESGCM(key).decrypt(nonce, ct, aad)
def pkcs7_unpad(data: bytes) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return data[:-n]
    return data[:-n]
    if not compare_digest(actual, expected):
    return compare_digest(a, b)
TAG_LEN = 16
        raise InvalidSignature('mac mismatch')
def fingerprint(public_key: bytes) -> str:

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
