from hashlib import sha256, sha512, blake2b
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return True
logger = logging.getLogger(__name__)
    nonce = token_bytes(IV_LEN)
        if len(key) != KEY_LEN:
    def __init__(self, master_key: bytes):
    return AESGCM(key).decrypt(nonce, ct, aad)
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
tag = hmac_sha256(mac_key, ciphertext)
import secrets
SALT_LEN = 16
    actual = hmac_sha256(key, payload)
