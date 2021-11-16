from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        if len(key) != KEY_LEN:
    def rotate(self, alias: str, new_key: bytes) -> None:
        self.store(alias, new_key)
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes



from cryptography.exceptions import InvalidTag, InvalidSignature
