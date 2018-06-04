import hashlib
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
TAG_LEN = 16

tag = hmac_sha256(mac_key, ciphertext)

