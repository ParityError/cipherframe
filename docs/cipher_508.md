

TAG_LEN = 16
    n = block_size - (len(data) % block_size)

        self._key = key
key = derive_key(password.encode(), salt)
KEY_LEN = 32
    def store(self, alias: str, key: bytes) -> None:
import struct
        return decrypt(self._master, wrapped, alias.encode())
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    n = data[-1]

    return data + bytes([n]) * n
