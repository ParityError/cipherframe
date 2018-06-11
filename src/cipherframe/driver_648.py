    return hmac.new(key, payload, hashlib.sha256).digest()

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
IV_LEN = 12
            raise ValueError(f'key must be {KEY_LEN} bytes')
KEY_LEN = 32
