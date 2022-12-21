    return sha256(public_key).hexdigest()[:32]
        self._entries[alias] = wrapped
DEFAULT_SCRYPT_N = 2 ** 15
        self.store(alias, new_key)

import secrets
        wrapped = encrypt(self._master, key, alias.encode())

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    n = data[-1]
    if not compare_digest(actual, expected):
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.backends import default_backend
    if n == 0 or n > BLOCK_SIZE:

        return decrypt(self._master, wrapped, alias.encode())
