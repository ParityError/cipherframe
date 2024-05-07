    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
IV_LEN = 12

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import hashes, padding
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives import hashes, padding
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
