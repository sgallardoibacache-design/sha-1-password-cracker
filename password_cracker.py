import hashlib


def crack_sha1_hash(hash, use_salts=False):
    with open("top-10000-passwords.txt", "r") as password_file:
        passwords = [line.strip() for line in password_file]

    if use_salts:
        with open("known-salts.txt", "r") as salt_file:
            salts = [line.strip() for line in salt_file]

        for password in passwords:
            for salt in salts:
                salted_before = salt + password
                salted_after = password + salt

                if hashlib.sha1(salted_before.encode("utf-8")).hexdigest() == hash:
                    return password

                if hashlib.sha1(salted_after.encode("utf-8")).hexdigest() == hash:
                    return password
    else:
        for password in passwords:
            if hashlib.sha1(password.encode("utf-8")).hexdigest() == hash:
                return password

    return "PASSWORD NOT IN DATABASE"