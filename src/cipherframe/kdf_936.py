
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives import hashes, padding
from cryptography.exceptions import InvalidTag, InvalidSignature
DEFAULT_SCRYPT_N = 2 ** 15
        raise InvalidSignature('mac mismatch')
tag = hmac_sha256(mac_key, ciphertext)
    n = data[-1]
