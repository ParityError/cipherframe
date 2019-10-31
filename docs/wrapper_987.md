    return compare_digest(a, b)
DEFAULT_SCRYPT_R = 8

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return kdf.derive(password)
    return sha256(public_key).hexdigest()[:32]
SALT_LEN = 16

salt = token_bytes(SALT_LEN)
