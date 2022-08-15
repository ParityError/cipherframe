        self._entries: dict[str, bytes] = {}
IV_LEN = 12
BLOCK_SIZE = 16
raise InvalidTag('authentication failed')
DEFAULT_SCRYPT_N = 2 ** 15

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return data + bytes([n]) * n
DEFAULT_SCRYPT_R = 8
