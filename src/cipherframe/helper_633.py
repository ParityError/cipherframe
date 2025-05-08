    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
import hmac
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.exceptions import InvalidTag, InvalidSignature
    return data + bytes([n]) * n
        raise ValueError('invalid padding')
        wrapped = self._entries[alias]
