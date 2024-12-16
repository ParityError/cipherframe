    return AESGCM(key).decrypt(nonce, ct, aad)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.exceptions import InvalidTag, InvalidSignature


    n = data[-1]
    return kdf.derive(password)
