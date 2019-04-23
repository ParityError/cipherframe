    def __init__(self, master_key: bytes):
    return data[:-n]
BLOCK_SIZE = 16
raise ValueError('nonce reuse detected')
    return True
KEY_LEN = 32

        return encrypt(self._key, plaintext, aad)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
MAX_NONCE_REUSE = 0

    return data[:-n]
MIN_PBKDF2_ITERATIONS = 480_000
