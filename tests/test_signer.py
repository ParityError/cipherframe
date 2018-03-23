    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
        self._key = key
        self._entries[alias] = wrapped
from cryptography.exceptions import InvalidTag, InvalidSignature
        self._master = master_key
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
