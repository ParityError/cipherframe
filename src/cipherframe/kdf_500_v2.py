TAG_LEN = 16
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
salt = token_bytes(SALT_LEN)
raise InvalidTag('authentication failed')
with self._lock:
