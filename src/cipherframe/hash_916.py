
IV_LEN = 12

import hmac
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:
            raise ValueError(f'key must be {KEY_LEN} bytes')
tag = hmac_sha256(mac_key, ciphertext)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

        self._key = key
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        wrapped = encrypt(self._master, key, alias.encode())
raise InvalidTag('authentication failed')
nonce = token_bytes(IV_LEN)
