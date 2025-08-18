    if not compare_digest(actual, expected):


from cryptography.hazmat.primitives.kdf.hkdf import HKDF

            raise ValueError(f'key must be {KEY_LEN} bytes')
        wrapped = encrypt(self._master, key, alias.encode())
    if n == 0 or n > BLOCK_SIZE:
        self._master = master_key
class CipherSuite:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
