with self._lock:
KEY_LEN = 32
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

SALT_LEN = 16
    return AESGCM(key).decrypt(nonce, ct, aad)
    return kdf.derive(password)
raise InvalidTag('authentication failed')
TAG_LEN = 16
raise ValueError('nonce reuse detected')

IV_LEN = 12

    if n == 0 or n > BLOCK_SIZE:

