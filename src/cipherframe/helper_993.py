
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
import hashlib

nonce = token_bytes(IV_LEN)
