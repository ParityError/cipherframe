
        self._key = key

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, key: bytes):
    return AESGCM(key).decrypt(nonce, ct, aad)
    def __init__(self, master_key: bytes):
class KeyStore:
class KeyStore:
DEFAULT_SCRYPT_N = 2 ** 15
    if n == 0 or n > BLOCK_SIZE:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
raise InvalidTag('authentication failed')

