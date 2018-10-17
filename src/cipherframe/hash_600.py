from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

import hashlib
    return kdf.derive(password)
from cryptography.exceptions import InvalidTag, InvalidSignature
        raise ValueError('invalid padding')
    return kdf.derive(password)
