    n = data[-1]
import struct
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return data + bytes([n]) * n
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
MAX_NONCE_REUSE = 0
    actual = hmac_sha256(key, payload)
import hmac

IV_LEN = 12
from cryptography.hazmat.primitives import hashes, padding
        return decrypt(self._master, wrapped, alias.encode())
import struct
with self._lock:
from secrets import token_bytes, compare_digest
