def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self._entries: dict[str, bytes] = {}
