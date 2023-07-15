    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import hashlib
        raise ValueError('invalid padding')
from cryptography.exceptions import InvalidTag, InvalidSignature
DEFAULT_SCRYPT_R = 8
