from api import AeroplanesAPI
from db_loader import save_data_to_db
from db_manager import DBManager


def user_interaction() -> None:
    countries = [
        "Japan","Spain", "Italy", "Brazil", "Germany"
    ]

    api = AeroplanesAPI()
    db = DBManager()

    choice = input("Обновить данные о самолетах из API перед запуском? (да/нет): ").strip().lower()
    if choice in ("да", "yes", "y", "д"):
        print("\nЗагрузка данных из API... Пожалуйста, подождите.")
        stats = save_data_to_db(countries, api, db)
        print("\nРезультаты загрузки:")
        for country, count in stats.items():
            print(f"- {country}: загружено {count} самолётов в воздухе")
        print(f"Всего загружено записей: {sum(stats.values())}")

    while True:
        print("\nВыберите действие:")
        print("1 — Показать список стран и количество самолетов в их воздушном пространстве")
        print("2 — Показать все самолеты (первые 20 записей)")
        print("3 — Показать среднюю скорость самолетов")
        print("4 — Показать самолеты со скоростью выше средней (топ-20)")
        print("5 — Найти самолеты по ключевому слову в позывном (например, ACA или DLH)")
        print("0 — Выход")

        command = input("Введите номер команды: ").strip()

        if command == "1":
            data = db.get_countries_and_aeroplanes_count()
            print("\nСтраны и количество самолетов:")
            for country, count in data:
                print(f"- {country}: {count} самолетов")

        elif command == "2":
            planes = db.get_all_aeroplanes()
            print(f"\nВсего самолетов в базе: {len(planes)}. Первые 20:")
            for plane in planes[:20]:
                print(f"- Страна: {plane[0]} | Позывной: {plane[2] or 'Нет'} | Скорость: {plane[4]} м/с")

        elif command == "3":
            avg_speed = db.get_avg_speed()
            print(f"\nСредняя скорость самолетов: {avg_speed} м/с")

        elif command == "4":
            fast_planes = db.get_aeroplanes_with_higher_speed()
            print(f"\nНайдено самолетов со скоростью выше средней: {len(fast_planes)}. Топ-20 самых быстрых:")
            for plane in fast_planes[:20]:
                print(f"- Страна: {plane[0]} | Позывной: {plane[1] or 'Нет'} | Скорость: {plane[3]} м/с")

        elif command == "5":
            keyword = input("Введите символы позывного (например, ACA): ").strip()
            found_planes = db.get_aeroplanes_with_keyword(keyword)
            print(f"\nНайдено самолетов с '{keyword}' в позывном: {len(found_planes)}")
            for plane in found_planes[:20]:
                print(f"- Страна: {plane[0]} | Позывной: {plane[1]} | Откуда: {plane[2]} | Скорость: {plane[3]} м/с")

        elif command == "0":
            print("Работа завершена.")
            break
        else:
            print("Неизвестная команда, попробуйте снова.")


if __name__ == "__main__":
    user_interaction()