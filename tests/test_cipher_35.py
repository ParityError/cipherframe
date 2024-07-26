
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
DEFAULT_SCRYPT_P = 1
TAG_LEN = 16

    return hmac.new(key, payload, hashlib.sha256).digest()
SALT_LEN = 16


