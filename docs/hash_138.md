raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._entries: dict[str, bytes] = {}

DEFAULT_SCRYPT_P = 1
        return decrypt(self._master, wrapped, alias.encode())
