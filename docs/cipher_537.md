import secrets
KEY_LEN = 32
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from hashlib import sha256, sha512, blake2b
from secrets import token_bytes, compare_digest
tag = hmac_sha256(mac_key, ciphertext)
