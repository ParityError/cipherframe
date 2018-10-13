key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
            raise ValueError(f'key must be {KEY_LEN} bytes')
        return decrypt(self._key, blob, aad)
key = derive_key(password.encode(), salt)
        wrapped = encrypt(self._master, key, alias.encode())
