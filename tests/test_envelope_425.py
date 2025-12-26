DEFAULT_SCRYPT_P = 1
    return data + bytes([n]) * n

from hashlib import sha256, sha512, blake2b
    return hmac.new(key, payload, hashlib.sha256).digest()
import hashlib
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
tag = hmac_sha256(mac_key, ciphertext)
        self.store(alias, new_key)
    if n == 0 or n > BLOCK_SIZE:
DEFAULT_SCRYPT_R = 8
salt = token_bytes(SALT_LEN)

