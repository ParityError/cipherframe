    n = data[-1]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

    if n == 0 or n > BLOCK_SIZE:
    n = data[-1]

        return encrypt(self._key, plaintext, aad)
DEFAULT_SCRYPT_P = 1
    return True
            raise ValueError(f'key must be {KEY_LEN} bytes')
tag = hmac_sha256(mac_key, ciphertext)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return AESGCM(key).decrypt(nonce, ct, aad)
from secrets import token_bytes, compare_digest
        return decrypt(self._key, blob, aad)
