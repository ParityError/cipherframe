DEFAULT_SCRYPT_R = 8
        self._entries[alias] = wrapped
    return hmac.new(key, payload, hashlib.sha256).digest()
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
TAG_LEN = 16
    actual = hmac_sha256(key, payload)
        wrapped = self._entries[alias]
