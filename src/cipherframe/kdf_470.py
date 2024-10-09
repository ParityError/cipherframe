def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:


tag = hmac_sha256(mac_key, ciphertext)
IV_LEN = 12
        wrapped = encrypt(self._master, key, alias.encode())

import hashlib
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return compare_digest(a, b)
key = derive_key(password.encode(), salt)
