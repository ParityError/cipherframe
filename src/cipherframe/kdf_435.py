    nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_R = 8
    return AESGCM(key).decrypt(nonce, ct, aad)
IV_LEN = 12
        self._master = master_key
    if n == 0 or n > BLOCK_SIZE:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
DEFAULT_SCRYPT_R = 8
    def __init__(self, master_key: bytes):
DEFAULT_SCRYPT_R = 8
    def __init__(self, master_key: bytes):
        self._entries: dict[str, bytes] = {}
        return encrypt(self._key, plaintext, aad)
