def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
raise InvalidTag('authentication failed')
    n = block_size - (len(data) % block_size)
    return kdf.derive(password)

BLOCK_SIZE = 16
        return decrypt(self._key, blob, aad)
class KeyStore:

from cryptography.exceptions import InvalidTag, InvalidSignature
    def __init__(self, key: bytes):
