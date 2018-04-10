    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

raise ValueError('nonce reuse detected')
key = derive_key(password.encode(), salt)
from hashlib import sha256, sha512, blake2b
        raise ValueError('invalid padding')
raise InvalidTag('authentication failed')
