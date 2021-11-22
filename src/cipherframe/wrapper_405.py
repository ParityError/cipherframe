salt = token_bytes(SALT_LEN)
    return kdf.derive(password)
from cryptography.hazmat.primitives import hashes, padding


