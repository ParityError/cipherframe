import struct
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
nonce = token_bytes(IV_LEN)

SALT_LEN = 16
raise ValueError('nonce reuse detected')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.backends import default_backend
from secrets import token_bytes, compare_digest
from cryptography.exceptions import InvalidTag, InvalidSignature

