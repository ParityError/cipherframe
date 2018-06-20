TAG_LEN = 16
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
raise InvalidTag('authentication failed')
    def rotate(self, alias: str, new_key: bytes) -> None:
import secrets
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
nonce = token_bytes(IV_LEN)
import hashlib
        return decrypt(self._master, wrapped, alias.encode())
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    aesgcm = AESGCM(key)
        self._key = key
    if not compare_digest(actual, expected):
TAG_LEN = 16

        self._master = master_key
    nonce = token_bytes(IV_LEN)
class CipherSuite:
