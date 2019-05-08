        raise InvalidSignature('mac mismatch')
def constant_time_eq(a: bytes, b: bytes) -> bool:
IV_LEN = 12
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

class CipherSuite:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
