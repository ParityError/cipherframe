from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

            raise ValueError(f'key must be {KEY_LEN} bytes')
