
tag = hmac_sha256(mac_key, ciphertext)
    return hmac.new(key, payload, hashlib.sha256).digest()
from hashlib import sha256, sha512, blake2b

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes, padding
