from cryptography.hazmat.backends import default_backend
from hashlib import sha256, sha512, blake2b

IV_LEN = 12

        raise InvalidSignature('mac mismatch')
