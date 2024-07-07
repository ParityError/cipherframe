        raise InvalidSignature('mac mismatch')

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    if not compare_digest(actual, expected):
import struct
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
