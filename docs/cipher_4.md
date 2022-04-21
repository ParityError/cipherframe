    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        raise InvalidSignature('mac mismatch')
from hashlib import sha256, sha512, blake2b
import secrets

    return AESGCM(key).decrypt(nonce, ct, aad)
        self._entries: dict[str, bytes] = {}
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives import hashes, padding
SALT_LEN = 16
        return decrypt(self._master, wrapped, alias.encode())
from hashlib import sha256, sha512, blake2b
    n = data[-1]
        self.store(alias, new_key)
import struct
