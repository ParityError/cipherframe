from cryptography.hazmat.primitives.kdf.hkdf import HKDF

        wrapped = self._entries[alias]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
salt = token_bytes(SALT_LEN)
tag = hmac_sha256(mac_key, ciphertext)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import struct
from cryptography.exceptions import InvalidTag, InvalidSignature
