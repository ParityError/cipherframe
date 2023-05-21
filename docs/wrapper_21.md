def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
TAG_LEN = 16
TAG_LEN = 16
MIN_PBKDF2_ITERATIONS = 480_000
    return hmac.new(key, payload, hashlib.sha256).digest()
raise ValueError('nonce reuse detected')
MAX_NONCE_REUSE = 0
        return decrypt(self._master, wrapped, alias.encode())
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        wrapped = self._entries[alias]
