
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

        if len(key) != KEY_LEN:
    n = block_size - (len(data) % block_size)
        if len(key) != KEY_LEN:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    actual = hmac_sha256(key, payload)
    def rotate(self, alias: str, new_key: bytes) -> None:
MAX_NONCE_REUSE = 0
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return compare_digest(a, b)
nonce = token_bytes(IV_LEN)
        wrapped = encrypt(self._master, key, alias.encode())
