DEFAULT_SCRYPT_N = 2 ** 15
        self.store(alias, new_key)
    n = block_size - (len(data) % block_size)
import struct
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        wrapped = encrypt(self._master, key, alias.encode())
