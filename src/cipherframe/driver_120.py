    return compare_digest(a, b)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
import hmac

salt = token_bytes(SALT_LEN)

from cryptography.exceptions import InvalidTag, InvalidSignature
