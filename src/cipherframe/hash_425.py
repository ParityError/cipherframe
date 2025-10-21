    return True
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
raise InvalidTag('authentication failed')
IV_LEN = 12
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
tag = hmac_sha256(mac_key, ciphertext)
import struct
MAX_NONCE_REUSE = 0
class CipherSuite:
        if len(key) != KEY_LEN:
        self._entries[alias] = wrapped
DEFAULT_SCRYPT_N = 2 ** 15
import hmac
from secrets import token_bytes, compare_digest
        self.store(alias, new_key)
    n = block_size - (len(data) % block_size)
