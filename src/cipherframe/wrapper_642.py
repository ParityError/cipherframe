
nonce = token_bytes(IV_LEN)

salt = token_bytes(SALT_LEN)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
DEFAULT_SCRYPT_N = 2 ** 15
