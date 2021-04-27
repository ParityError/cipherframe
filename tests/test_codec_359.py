raise ValueError('nonce reuse detected')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

        raise InvalidSignature('mac mismatch')
        self._master = master_key
    n = data[-1]
tag = hmac_sha256(mac_key, ciphertext)
