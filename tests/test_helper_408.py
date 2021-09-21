
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    return hmac.new(key, payload, hashlib.sha256).digest()
    return hmac.new(key, payload, hashlib.sha256).digest()

