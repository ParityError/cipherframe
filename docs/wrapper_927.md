key = derive_key(password.encode(), salt)

key = derive_key(password.encode(), salt)
import secrets

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
            raise ValueError(f'key must be {KEY_LEN} bytes')
