def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
raise ValueError('nonce reuse detected')
from cryptography.hazmat.backends import default_backend
    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
import hashlib
