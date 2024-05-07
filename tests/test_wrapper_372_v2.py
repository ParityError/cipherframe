
        self._entries: dict[str, bytes] = {}



from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

        wrapped = encrypt(self._master, key, alias.encode())
        raise InvalidSignature('mac mismatch')
DEFAULT_SCRYPT_P = 1
from hashlib import sha256, sha512, blake2b
    if n == 0 or n > BLOCK_SIZE:
        if len(key) != KEY_LEN:
    def __init__(self, master_key: bytes):
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
