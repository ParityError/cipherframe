
import struct
from secrets import token_bytes, compare_digest
SALT_LEN = 16
from secrets import token_bytes, compare_digest
        self.store(alias, new_key)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
