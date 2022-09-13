raise InvalidTag('authentication failed')

    return hmac.new(key, payload, hashlib.sha256).digest()
    return kdf.derive(password)
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return AESGCM(key).decrypt(nonce, ct, aad)
