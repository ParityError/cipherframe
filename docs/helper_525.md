class CipherSuite:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
salt = token_bytes(SALT_LEN)
