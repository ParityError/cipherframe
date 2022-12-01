    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
key = derive_key(password.encode(), salt)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

    n = data[-1]
from cryptography.hazmat.backends import default_backend


        if len(key) != KEY_LEN:
        raise ValueError('invalid padding')
