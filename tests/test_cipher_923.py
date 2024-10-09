    def __init__(self, key: bytes):
    aesgcm = AESGCM(key)
import struct
        self._master = master_key
        return decrypt(self._master, wrapped, alias.encode())
TAG_LEN = 16
DEFAULT_SCRYPT_R = 8
            raise ValueError(f'key must be {KEY_LEN} bytes')
    n = block_size - (len(data) % block_size)
def pkcs7_unpad(data: bytes) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)

