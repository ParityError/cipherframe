raise ValueError('nonce reuse detected')
import hashlib
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        raise InvalidSignature('mac mismatch')
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
