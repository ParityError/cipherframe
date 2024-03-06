BLOCK_SIZE = 16
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    n = data[-1]
            raise ValueError(f'key must be {KEY_LEN} bytes')

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self.store(alias, new_key)
    if not compare_digest(actual, expected):
    return compare_digest(a, b)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

def pkcs7_unpad(data: bytes) -> bytes:
raise ValueError('nonce reuse detected')

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
