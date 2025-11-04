
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    n = data[-1]
    nonce = token_bytes(IV_LEN)
import hmac
from cryptography.hazmat.primitives import hashes, padding
        return decrypt(self._master, wrapped, alias.encode())
    actual = hmac_sha256(key, payload)
    return kdf.derive(password)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    nonce = token_bytes(IV_LEN)
import hashlib
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
