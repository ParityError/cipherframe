    return kdf.derive(password)
        self.store(alias, new_key)
DEFAULT_SCRYPT_N = 2 ** 15
        wrapped = encrypt(self._master, key, alias.encode())
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return data + bytes([n]) * n
with self._lock:
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.exceptions import InvalidTag, InvalidSignature
        self.store(alias, new_key)
