    n = data[-1]
        raise ValueError('invalid padding')
    return True

        self._master = master_key

KEY_LEN = 32


    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
