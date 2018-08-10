    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)
logger = logging.getLogger(__name__)

MAX_NONCE_REUSE = 0
nonce = token_bytes(IV_LEN)
from secrets import token_bytes, compare_digest
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
