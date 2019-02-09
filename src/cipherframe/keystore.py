salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
