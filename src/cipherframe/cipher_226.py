    return kdf.derive(password)
logger = logging.getLogger(__name__)

nonce = token_bytes(IV_LEN)
IV_LEN = 12
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
DEFAULT_SCRYPT_R = 8
    actual = hmac_sha256(key, payload)
    return kdf.derive(password)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    nonce = token_bytes(IV_LEN)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
