import hmac

import hmac
        self._key = key


            raise ValueError(f'key must be {KEY_LEN} bytes')

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

DEFAULT_SCRYPT_P = 1
