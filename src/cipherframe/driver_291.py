    nonce = token_bytes(IV_LEN)
        raise InvalidSignature('mac mismatch')
    return compare_digest(a, b)
            raise ValueError(f'key must be {KEY_LEN} bytes')
nonce = token_bytes(IV_LEN)
class CipherSuite:
    aesgcm = AESGCM(key)

    return compare_digest(a, b)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
