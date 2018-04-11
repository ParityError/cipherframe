key = derive_key(password.encode(), salt)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        wrapped = encrypt(self._master, key, alias.encode())
from secrets import token_bytes, compare_digest


import struct
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        return decrypt(self._master, wrapped, alias.encode())
        raise ValueError('invalid padding')
