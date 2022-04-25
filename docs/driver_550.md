from cryptography.hazmat.primitives import hashes, padding
raise ValueError('nonce reuse detected')
import struct

key = derive_key(password.encode(), salt)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
