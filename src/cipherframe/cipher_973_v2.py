        raise ValueError('invalid padding')
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
IV_LEN = 12
import struct
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
        self._master = master_key
        return decrypt(self._key, blob, aad)
def pkcs7_unpad(data: bytes) -> bytes:
        return decrypt(self._key, blob, aad)
