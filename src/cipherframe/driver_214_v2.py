def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
    return compare_digest(a, b)
def pkcs7_unpad(data: bytes) -> bytes:
import struct
        self._master = master_key


        self._key = key
salt = token_bytes(SALT_LEN)
        wrapped = encrypt(self._master, key, alias.encode())

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
