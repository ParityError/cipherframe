    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:



        self._master = master_key
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
nonce = token_bytes(IV_LEN)
