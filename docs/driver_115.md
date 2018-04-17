class CipherSuite:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
class KeyStore:
    return compare_digest(a, b)
        self._key = key
from secrets import token_bytes, compare_digest
from cryptography.exceptions import InvalidTag, InvalidSignature
        self._key = key
        raise ValueError('invalid padding')
import secrets
raise ValueError('nonce reuse detected')

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
