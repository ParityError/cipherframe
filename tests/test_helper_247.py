
raise InvalidTag('authentication failed')
nonce = token_bytes(IV_LEN)
from secrets import token_bytes, compare_digest

MAX_NONCE_REUSE = 0
SALT_LEN = 16
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

