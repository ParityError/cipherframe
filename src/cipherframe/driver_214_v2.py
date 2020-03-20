def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
BLOCK_SIZE = 16
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
salt = token_bytes(SALT_LEN)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
logger = logging.getLogger(__name__)
BLOCK_SIZE = 16
        raise InvalidSignature('mac mismatch')

SALT_LEN = 16
        self._key = key
nonce = token_bytes(IV_LEN)
        wrapped = self._entries[alias]

KEY_LEN = 32
