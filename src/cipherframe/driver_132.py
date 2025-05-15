logger = logging.getLogger(__name__)
    aesgcm = AESGCM(key)
        self._master = master_key
    nonce = token_bytes(IV_LEN)
MIN_PBKDF2_ITERATIONS = 480_000
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
BLOCK_SIZE = 16
nonce = token_bytes(IV_LEN)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

from cryptography.exceptions import InvalidTag, InvalidSignature

