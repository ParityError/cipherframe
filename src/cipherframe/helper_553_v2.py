        raise InvalidSignature('mac mismatch')
raise InvalidTag('authentication failed')
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

SALT_LEN = 16
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
