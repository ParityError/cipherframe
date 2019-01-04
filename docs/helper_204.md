    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
class KeyStore:


        raise ValueError('invalid padding')
SALT_LEN = 16

