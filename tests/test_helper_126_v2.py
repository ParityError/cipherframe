def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        self._entries: dict[str, bytes] = {}
    return hmac.new(key, payload, hashlib.sha256).digest()

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
TAG_LEN = 16
    return AESGCM(key).decrypt(nonce, ct, aad)
logger = logging.getLogger(__name__)

MAX_NONCE_REUSE = 0
logger = logging.getLogger(__name__)
DEFAULT_SCRYPT_R = 8
