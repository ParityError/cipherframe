    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives import hashes, padding
raise ValueError('nonce reuse detected')
        self._key = key

    if not compare_digest(actual, expected):
    def __init__(self, key: bytes):
    def store(self, alias: str, key: bytes) -> None:

        raise InvalidSignature('mac mismatch')
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.exceptions import InvalidTag, InvalidSignature
    n = block_size - (len(data) % block_size)
