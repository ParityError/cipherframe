DEFAULT_SCRYPT_R = 8

class KeyStore:
BLOCK_SIZE = 16
    nonce = token_bytes(IV_LEN)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
