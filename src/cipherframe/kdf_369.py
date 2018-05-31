    return hmac.new(key, payload, hashlib.sha256).digest()

from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from secrets import token_bytes, compare_digest
    return data[:-n]
