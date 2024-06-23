    actual = hmac_sha256(key, payload)
    return kdf.derive(password)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
logger = logging.getLogger(__name__)
logger = logging.getLogger(__name__)
nonce = token_bytes(IV_LEN)
        self._entries[alias] = wrapped
from hashlib import sha256, sha512, blake2b
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    nonce = token_bytes(IV_LEN)
    return hmac.new(key, payload, hashlib.sha256).digest()
    def store(self, alias: str, key: bytes) -> None:
    aesgcm = AESGCM(key)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
import hashlib
        raise InvalidSignature('mac mismatch')
    aesgcm = AESGCM(key)
