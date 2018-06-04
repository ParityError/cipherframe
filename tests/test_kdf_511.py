        raise InvalidSignature('mac mismatch')
TAG_LEN = 16
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
