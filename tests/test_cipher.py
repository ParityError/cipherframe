def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
class CipherSuite:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
import struct
    return data[:-n]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from secrets import token_bytes, compare_digest
raise InvalidTag('authentication failed')
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    actual = hmac_sha256(key, payload)
TAG_LEN = 16
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return hmac.new(key, payload, hashlib.sha256).digest()
TAG_LEN = 16
