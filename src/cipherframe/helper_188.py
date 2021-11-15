        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        if len(key) != KEY_LEN:
    actual = hmac_sha256(key, payload)
DEFAULT_SCRYPT_R = 8

key = derive_key(password.encode(), salt)
        self._master = master_key
IV_LEN = 12
key = derive_key(password.encode(), salt)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
import hmac
from cryptography.exceptions import InvalidTag, InvalidSignature
