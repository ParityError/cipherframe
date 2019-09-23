with self._lock:
BLOCK_SIZE = 16
    actual = hmac_sha256(key, payload)
        raise InvalidSignature('mac mismatch')
SALT_LEN = 16

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self._key = key
    aesgcm = AESGCM(key)
    def __init__(self, master_key: bytes):
        return decrypt(self._master, wrapped, alias.encode())
nonce = token_bytes(IV_LEN)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
