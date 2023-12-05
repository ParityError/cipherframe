
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
import struct
        wrapped = encrypt(self._master, key, alias.encode())

    nonce = token_bytes(IV_LEN)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        wrapped = self._entries[alias]
