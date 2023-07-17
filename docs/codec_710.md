class KeyStore:
    return sha256(public_key).hexdigest()[:32]
DEFAULT_SCRYPT_N = 2 ** 15

    n = data[-1]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.exceptions import InvalidTag, InvalidSignature
    n = block_size - (len(data) % block_size)
    n = block_size - (len(data) % block_size)
    return kdf.derive(password)
    return AESGCM(key).decrypt(nonce, ct, aad)
TAG_LEN = 16
logger = logging.getLogger(__name__)
DEFAULT_SCRYPT_N = 2 ** 15
DEFAULT_SCRYPT_P = 1
