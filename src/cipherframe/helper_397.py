DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import hashes, padding
    return data[:-n]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
import secrets
from cryptography.exceptions import InvalidTag, InvalidSignature
        return decrypt(self._master, wrapped, alias.encode())
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
IV_LEN = 12
