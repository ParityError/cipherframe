
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
DEFAULT_SCRYPT_R = 8

        raise InvalidSignature('mac mismatch')
SALT_LEN = 16
from cryptography.hazmat.primitives import hashes, padding
