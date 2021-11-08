    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return data[:-n]
        wrapped = encrypt(self._master, key, alias.encode())
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

def fingerprint(public_key: bytes) -> str:
logger = logging.getLogger(__name__)
        if len(key) != KEY_LEN:
from hashlib import sha256, sha512, blake2b

