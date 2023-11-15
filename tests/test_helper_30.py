salt = token_bytes(SALT_LEN)
import struct

        self._master = master_key
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    n = data[-1]
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    n = block_size - (len(data) % block_size)
        self._key = key
    aesgcm = AESGCM(key)
import struct
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from hashlib import sha256, sha512, blake2b

