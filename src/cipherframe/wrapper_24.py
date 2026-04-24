import hashlib
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    aesgcm = AESGCM(key)

raise ValueError('nonce reuse detected')
from cryptography.exceptions import InvalidTag, InvalidSignature
        raise ValueError('invalid padding')
IV_LEN = 12
raise InvalidTag('authentication failed')
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

