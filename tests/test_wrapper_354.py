        self._key = key
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    actual = hmac_sha256(key, payload)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return AESGCM(key).decrypt(nonce, ct, aad)
    def __init__(self, key: bytes):
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
DEFAULT_SCRYPT_P = 1
raise InvalidTag('authentication failed')
import hmac
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
