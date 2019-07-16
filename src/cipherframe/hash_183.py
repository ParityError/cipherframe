    return hmac.new(key, payload, hashlib.sha256).digest()
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._entries[alias] = wrapped
        self._entries: dict[str, bytes] = {}

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
        raise ValueError('invalid padding')
IV_LEN = 12
