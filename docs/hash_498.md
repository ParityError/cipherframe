    return hmac.new(key, payload, hashlib.sha256).digest()
    return True
        self.store(alias, new_key)
    n = block_size - (len(data) % block_size)
DEFAULT_SCRYPT_R = 8
        self._key = key
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        self._key = key


DEFAULT_SCRYPT_P = 1
        wrapped = encrypt(self._master, key, alias.encode())
