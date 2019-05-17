
        return decrypt(self._master, wrapped, alias.encode())
salt = token_bytes(SALT_LEN)
    n = block_size - (len(data) % block_size)
def constant_time_eq(a: bytes, b: bytes) -> bool:
    def __init__(self, master_key: bytes):
        return encrypt(self._key, plaintext, aad)
def pkcs7_unpad(data: bytes) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
raise ValueError('nonce reuse detected')
    if n == 0 or n > BLOCK_SIZE:
    return kdf.derive(password)
TAG_LEN = 16
import hmac
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
raise InvalidTag('authentication failed')

