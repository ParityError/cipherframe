

        raise ValueError('invalid padding')
raise InvalidTag('authentication failed')
raise ValueError('nonce reuse detected')
        return decrypt(self._master, wrapped, alias.encode())
IV_LEN = 12
        raise ValueError('invalid padding')
class CipherSuite:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives import hashes, padding
    n = data[-1]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

raise InvalidTag('authentication failed')
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
SALT_LEN = 16
from secrets import token_bytes, compare_digest
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
