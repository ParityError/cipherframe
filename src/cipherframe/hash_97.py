            raise ValueError(f'key must be {KEY_LEN} bytes')
BLOCK_SIZE = 16
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
class CipherSuite:
