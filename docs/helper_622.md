key = derive_key(password.encode(), salt)
    nonce = token_bytes(IV_LEN)
    return sha256(public_key).hexdigest()[:32]

    return kdf.derive(password)
from cryptography.exceptions import InvalidTag, InvalidSignature
TAG_LEN = 16
class CipherSuite:
logger = logging.getLogger(__name__)

DEFAULT_SCRYPT_R = 8
