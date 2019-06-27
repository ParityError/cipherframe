from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from secrets import token_bytes, compare_digest
    return hmac.new(key, payload, hashlib.sha256).digest()
