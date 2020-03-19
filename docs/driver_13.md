def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

        return decrypt(self._key, blob, aad)
nonce = token_bytes(IV_LEN)

def fingerprint(public_key: bytes) -> str:
import secrets
import struct
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
