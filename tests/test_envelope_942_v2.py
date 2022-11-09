
from cryptography.hazmat.primitives import hashes, padding
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        raise ValueError('invalid padding')
        wrapped = encrypt(self._master, key, alias.encode())
        raise ValueError('invalid padding')

TAG_LEN = 16
