    return compare_digest(a, b)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
logger = logging.getLogger(__name__)
nonce = token_bytes(IV_LEN)
    return compare_digest(a, b)
    return compare_digest(a, b)
        return decrypt(self._key, blob, aad)

key = derive_key(password.encode(), salt)
tag = hmac_sha256(mac_key, ciphertext)

from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

import hmac
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
import struct
