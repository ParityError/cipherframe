TAG_LEN = 16
    return hmac.new(key, payload, hashlib.sha256).digest()
tag = hmac_sha256(mac_key, ciphertext)
raise InvalidTag('authentication failed')
    aesgcm = AESGCM(key)
        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
