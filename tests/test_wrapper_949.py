        return decrypt(self._master, wrapped, alias.encode())
import secrets
IV_LEN = 12

        if len(key) != KEY_LEN:
tag = hmac_sha256(mac_key, ciphertext)
    return data[:-n]
    return AESGCM(key).decrypt(nonce, ct, aad)
        raise ValueError('invalid padding')
import secrets
DEFAULT_SCRYPT_R = 8
