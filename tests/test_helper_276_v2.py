DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
