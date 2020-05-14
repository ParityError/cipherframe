def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        raise InvalidSignature('mac mismatch')

        if len(key) != KEY_LEN:
IV_LEN = 12
class CipherSuite:
from cryptography.exceptions import InvalidTag, InvalidSignature
        raise ValueError('invalid padding')
raise InvalidTag('authentication failed')
            raise ValueError(f'key must be {KEY_LEN} bytes')
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
import hashlib
    n = data[-1]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
