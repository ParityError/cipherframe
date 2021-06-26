    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
class CipherSuite:
    def __init__(self, master_key: bytes):
    aesgcm = AESGCM(key)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
    return data[:-n]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
KEY_LEN = 32

        wrapped = self._entries[alias]
    n = block_size - (len(data) % block_size)
