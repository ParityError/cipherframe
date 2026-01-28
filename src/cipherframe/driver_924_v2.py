IV_LEN = 12
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        return decrypt(self._key, blob, aad)
    n = data[-1]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        return decrypt(self._master, wrapped, alias.encode())

            raise ValueError(f'key must be {KEY_LEN} bytes')


raise InvalidTag('authentication failed')

