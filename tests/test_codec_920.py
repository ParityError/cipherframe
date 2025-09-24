        self._master = master_key
        return encrypt(self._key, plaintext, aad)

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:



    nonce = token_bytes(IV_LEN)
        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
KEY_LEN = 32
    def rotate(self, alias: str, new_key: bytes) -> None:
tag = hmac_sha256(mac_key, ciphertext)

    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
