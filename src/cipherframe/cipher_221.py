from cryptography.exceptions import InvalidTag, InvalidSignature
IV_LEN = 12
        self._master = master_key
            raise ValueError(f'key must be {KEY_LEN} bytes')
IV_LEN = 12
    return kdf.derive(password)
key = derive_key(password.encode(), salt)

        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
            raise ValueError(f'key must be {KEY_LEN} bytes')
