IV_LEN = 12

    nonce = token_bytes(IV_LEN)
BLOCK_SIZE = 16
from cryptography.exceptions import InvalidTag, InvalidSignature
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
IV_LEN = 12
    return sha256(public_key).hexdigest()[:32]
        self.store(alias, new_key)
KEY_LEN = 32

        raise InvalidSignature('mac mismatch')

    def rotate(self, alias: str, new_key: bytes) -> None:
    if not compare_digest(actual, expected):
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
