    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from hashlib import sha256, sha512, blake2b


