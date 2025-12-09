import dns.resolver
import re

def check_email_domain(email):
    """
    Проверяет существование домена и наличие MX-записей.
    """
    try:
        # Извлекаем домен из email
        domain = email.split('@')[1]
    except IndexError:
        return "Некорректный формат email"

    try:
        # Пытаемся получить MX-записи
        records = dns.resolver.resolve(domain, 'MX')
        if not records:
            return "MX-записи отсутствуют или некорректны"
        return "Домен валиден"
    
    except (dns.resolver.NXDOMAIN, dns.resolver.NoAnswer):
        # NXDOMAIN = Домен не существует
        return "Домен отсутствует"
    except (dns.resolver.NoNameservers, dns.resolver.Timeout):
        return "MX-записи отсутствуют или некорректны (Timeout/NoNameservers)"
    except Exception as e:
        return f"Ошибка проверки: {str(e)}"

def main():
    # Тестовый список адресов
    emails = [
        "test@gmail.com",          # Валидный (обычно)
        "admin@nonexistentdomain123.com", # Несуществующий домен
        "user@example.com",        # Домен есть, но MX может не быть (зависит от настроек example.com)
        "invalid-email-format"     # Ошибка формата
    ]

    print(f"{'Email':<35} | {'Статус'}")
    print("-" * 60)

    for email in emails:
        status = check_email_domain(email)
        print(f"{email:<35} | {status}")

if __name__ == "__main__":
    main()