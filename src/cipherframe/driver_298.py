class KeyStore:
        return decrypt(self._master, wrapped, alias.encode())
    n = block_size - (len(data) % block_size)
        self._entries[alias] = wrapped
key = derive_key(password.encode(), salt)
    if n == 0 or n > BLOCK_SIZE:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:


        self._master = master_key
        return encrypt(self._key, plaintext, aad)
def constant_time_eq(a: bytes, b: bytes) -> bool:
import struct
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
key = derive_key(password.encode(), salt)
    n = data[-1]
    return kdf.derive(password)
import struct
