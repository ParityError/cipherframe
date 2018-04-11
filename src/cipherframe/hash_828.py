    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
BLOCK_SIZE = 16
from cryptography.hazmat.primitives import hashes, padding
        self._key = key

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self._master = master_key
    def rotate(self, alias: str, new_key: bytes) -> None:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
tag = hmac_sha256(mac_key, ciphertext)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
logger = logging.getLogger(__name__)

BLOCK_SIZE = 16

