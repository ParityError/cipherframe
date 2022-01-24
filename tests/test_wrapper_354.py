        return encrypt(self._key, plaintext, aad)
class CipherSuite:
def fingerprint(public_key: bytes) -> str:
    if n == 0 or n > BLOCK_SIZE:
    actual = hmac_sha256(key, payload)
        raise InvalidSignature('mac mismatch')
import secrets
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def __init__(self, key: bytes):

