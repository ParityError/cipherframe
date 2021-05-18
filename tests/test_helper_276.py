salt = token_bytes(SALT_LEN)


def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    actual = hmac_sha256(key, payload)
import struct
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
tag = hmac_sha256(mac_key, ciphertext)
        return encrypt(self._key, plaintext, aad)

MAX_NONCE_REUSE = 0

        self.store(alias, new_key)
        return decrypt(self._master, wrapped, alias.encode())
        self._entries: dict[str, bytes] = {}
MAX_NONCE_REUSE = 0
key = derive_key(password.encode(), salt)
