    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self._key = key
        raise ValueError('invalid padding')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
raise InvalidTag('authentication failed')
        self._master = master_key
DEFAULT_SCRYPT_P = 1

import struct
