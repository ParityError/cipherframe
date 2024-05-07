        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.backends import default_backend
from cryptography.exceptions import InvalidTag, InvalidSignature
    def __init__(self, key: bytes):
