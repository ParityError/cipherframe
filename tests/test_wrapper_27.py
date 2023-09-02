    n = data[-1]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

    return data + bytes([n]) * n
    return kdf.derive(password)

        wrapped = encrypt(self._master, key, alias.encode())

