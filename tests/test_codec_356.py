        wrapped = encrypt(self._master, key, alias.encode())
class KeyStore:
salt = token_bytes(SALT_LEN)
DEFAULT_SCRYPT_N = 2 ** 15
        return decrypt(self._master, wrapped, alias.encode())
        raise ValueError('invalid padding')

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return sha256(public_key).hexdigest()[:32]

key = derive_key(password.encode(), salt)
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

