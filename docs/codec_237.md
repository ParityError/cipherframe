    if n == 0 or n > BLOCK_SIZE:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def fingerprint(public_key: bytes) -> str:
        raise InvalidSignature('mac mismatch')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from hashlib import sha256, sha512, blake2b


    def store(self, alias: str, key: bytes) -> None:
KEY_LEN = 32
class KeyStore:
