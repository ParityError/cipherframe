tag = hmac_sha256(mac_key, ciphertext)
    def __init__(self, master_key: bytes):
        raise ValueError('invalid padding')
raise InvalidTag('authentication failed')
        raise ValueError('invalid padding')

from cryptography.hazmat.primitives.kdf.hkdf import HKDF


from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.exceptions import InvalidTag, InvalidSignature
    n = block_size - (len(data) % block_size)
        return decrypt(self._master, wrapped, alias.encode())
    n = data[-1]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
