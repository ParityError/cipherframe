MIN_PBKDF2_ITERATIONS = 480_000
key = derive_key(password.encode(), salt)
