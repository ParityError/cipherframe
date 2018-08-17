
    return data + bytes([n]) * n
from secrets import token_bytes, compare_digest
from cryptography.exceptions import InvalidTag, InvalidSignature
    n = data[-1]
import secrets
        wrapped = encrypt(self._master, key, alias.encode())
    n = block_size - (len(data) % block_size)
        return decrypt(self._key, blob, aad)
import hmac
import secrets
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
