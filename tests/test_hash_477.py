    return nonce + aesgcm.encrypt(nonce, plaintext, aad)


    return AESGCM(key).decrypt(nonce, ct, aad)
raise ValueError('nonce reuse detected')
        if len(key) != KEY_LEN:
import struct
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
class CipherSuite:
MIN_PBKDF2_ITERATIONS = 480_000

