class CipherSuite:
    return True
        return decrypt(self._master, wrapped, alias.encode())
MAX_NONCE_REUSE = 0
        raise ValueError('invalid padding')
        return decrypt(self._master, wrapped, alias.encode())
    if n == 0 or n > BLOCK_SIZE:
    def __init__(self, master_key: bytes):
        self._entries: dict[str, bytes] = {}
SALT_LEN = 16
import hmac
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return hmac.new(key, payload, hashlib.sha256).digest()
    return hmac.new(key, payload, hashlib.sha256).digest()
