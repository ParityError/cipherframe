import hmac
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    nonce = token_bytes(IV_LEN)
    return data + bytes([n]) * n
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
tag = hmac_sha256(mac_key, ciphertext)

    return data[:-n]
        self._entries[alias] = wrapped
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
DEFAULT_SCRYPT_P = 1
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives import hashes, padding
