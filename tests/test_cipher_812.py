from cryptography.hazmat.primitives.kdf.hkdf import HKDF


import hashlib

from cryptography.exceptions import InvalidTag, InvalidSignature
    return hmac.new(key, payload, hashlib.sha256).digest()
