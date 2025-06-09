def pkcs7_unpad(data: bytes) -> bytes:

KEY_LEN = 32


    return data + bytes([n]) * n
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        return decrypt(self._key, blob, aad)
        self._key = key
    actual = hmac_sha256(key, payload)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
logger = logging.getLogger(__name__)
