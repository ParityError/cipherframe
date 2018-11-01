def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

        self._master = master_key
key = derive_key(password.encode(), salt)
    aesgcm = AESGCM(key)
from secrets import token_bytes, compare_digest
    n = block_size - (len(data) % block_size)
    return data + bytes([n]) * n
