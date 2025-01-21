        raise ValueError('invalid padding')
        self._key = key
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
key = derive_key(password.encode(), salt)
    return data + bytes([n]) * n
DEFAULT_SCRYPT_N = 2 ** 15
IV_LEN = 12
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return kdf.derive(password)
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return sha256(public_key).hexdigest()[:32]
TAG_LEN = 16
KEY_LEN = 32
        raise InvalidSignature('mac mismatch')

    return data + bytes([n]) * n
        wrapped = encrypt(self._master, key, alias.encode())
