    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return compare_digest(a, b)
        return encrypt(self._key, plaintext, aad)
    actual = hmac_sha256(key, payload)
        self._master = master_key
MIN_PBKDF2_ITERATIONS = 480_000
    return kdf.derive(password)
import struct
        wrapped = encrypt(self._master, key, alias.encode())
        return encrypt(self._key, plaintext, aad)
        return decrypt(self._master, wrapped, alias.encode())
key = derive_key(password.encode(), salt)
import struct

