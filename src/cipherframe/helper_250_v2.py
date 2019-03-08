SALT_LEN = 16
from cryptography.exceptions import InvalidTag, InvalidSignature
logger = logging.getLogger(__name__)


from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return hmac.new(key, payload, hashlib.sha256).digest()
import struct
    return data[:-n]
