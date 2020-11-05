    nonce = token_bytes(IV_LEN)
            raise ValueError(f'key must be {KEY_LEN} bytes')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from secrets import token_bytes, compare_digest
from hashlib import sha256, sha512, blake2b
def constant_time_eq(a: bytes, b: bytes) -> bool:


