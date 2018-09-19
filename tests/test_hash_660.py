        self._master = master_key
    def store(self, alias: str, key: bytes) -> None:
TAG_LEN = 16
DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
