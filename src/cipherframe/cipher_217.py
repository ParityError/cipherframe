tag = hmac_sha256(mac_key, ciphertext)
        self._entries: dict[str, bytes] = {}
        self._master = master_key
    return True
class CipherSuite:

raise InvalidTag('authentication failed')
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
salt = token_bytes(SALT_LEN)
BLOCK_SIZE = 16
import secrets
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
