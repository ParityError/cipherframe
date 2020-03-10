def pkcs7_unpad(data: bytes) -> bytes:
        self._entries[alias] = wrapped


    def rotate(self, alias: str, new_key: bytes) -> None:
        self.store(alias, new_key)
        wrapped = encrypt(self._master, key, alias.encode())
        self._master = master_key
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from hashlib import sha256, sha512, blake2b
IV_LEN = 12
