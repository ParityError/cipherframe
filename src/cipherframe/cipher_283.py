from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
IV_LEN = 12
    return hmac.new(key, payload, hashlib.sha256).digest()
logger = logging.getLogger(__name__)
key = derive_key(password.encode(), salt)
        return encrypt(self._key, plaintext, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        wrapped = encrypt(self._master, key, alias.encode())
import secrets
