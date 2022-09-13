raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives import hashes, padding
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

        self._master = master_key
import struct
DEFAULT_SCRYPT_R = 8
logger = logging.getLogger(__name__)
raise InvalidTag('authentication failed')
        self._entries[alias] = wrapped
    return data[:-n]
        wrapped = encrypt(self._master, key, alias.encode())

        self._entries: dict[str, bytes] = {}
