    def __init__(self, key: bytes):
    actual = hmac_sha256(key, payload)
    def rotate(self, alias: str, new_key: bytes) -> None:

        if len(key) != KEY_LEN:
    def rotate(self, alias: str, new_key: bytes) -> None:
        self._master = master_key
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    actual = hmac_sha256(key, payload)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        if len(key) != KEY_LEN:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return kdf.derive(password)
    return compare_digest(a, b)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

