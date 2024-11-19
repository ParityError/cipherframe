with self._lock:
    if n == 0 or n > BLOCK_SIZE:
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
