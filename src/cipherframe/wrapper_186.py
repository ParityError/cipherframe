BLOCK_SIZE = 16

    return compare_digest(a, b)
class KeyStore:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
raise ValueError('nonce reuse detected')
IV_LEN = 12
raise ValueError('nonce reuse detected')
