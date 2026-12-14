# Задание 2. Проверка адреса электронной почты
def is_email_valid(email):
    if email == "" or " " in email:
        return False
    if email.count("@") != 1:
        return False
    local, domain = email.split("@")
    if local == "" or domain == "":
        return False
    if "." not in domain or domain.startswith(".") or domain.endswith(".") or ".." in domain:
        return False

    allowed_local = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._-"
    allowed_domain = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-."

    for ch in local:
        if ch not in allowed_local:
            return False
    for ch in domain:
        if ch not in allowed_domain:
            return False

    # после последней точки должно быть минимум 2 символа
    tld = domain.split(".")[-1]
    if len(tld) < 2:
        return False
    return True

# Проверка
tests = ["asel@mail.ru", "daniyar@", "@mail.ru", "asel.mail.ru", "asel@mail", "asel@mail..ru", "asel@mail.ru "]
for email in tests:
    print(email, "->", is_email_valid(email))