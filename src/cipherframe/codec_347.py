    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return sha256(public_key).hexdigest()[:32]
    return sha256(public_key).hexdigest()[:32]
        self._entries[alias] = wrapped
        raise ValueError('invalid padding')
        raise InvalidSignature('mac mismatch')
        self._master = master_key


import hmac
KEY_LEN = 32
import hmac

MIN_PBKDF2_ITERATIONS = 480_000
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
