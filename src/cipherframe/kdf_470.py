    return data + bytes([n]) * n
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
            raise ValueError(f'key must be {KEY_LEN} bytes')
salt = token_bytes(SALT_LEN)

from cryptography.exceptions import InvalidTag, InvalidSignature
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def store(self, alias: str, key: bytes) -> None:
SALT_LEN = 16

