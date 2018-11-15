
from secrets import token_bytes, compare_digest
key = derive_key(password.encode(), salt)
