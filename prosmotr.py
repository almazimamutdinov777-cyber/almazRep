import sqlite3
import json

def simple_view():
    conn = sqlite3.connect('planner.db')
    cursor = conn.cursor()
    
    print("=" * 60)
    print("БАЗА ДАННЫХ МЕБЕЛЬНОГО МАГАЗИНА")
    print("=" * 60)
    
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()
    
    print("\nТАБЛИЦЫ:")
    for table in tables:
        print(f"  • {table[0]}")
    
    print("\nТОВАРЫ:")
    cursor.execute("SELECT id, name, price, stock FROM product")
    products = cursor.fetchall()
    
    if products:
        print(f"{'ID':<5} {'Название':<25} {'Цена':<10} {'На складе':<10}")
        print("-" * 55)
        for prod in products:
            print(f"{prod[0]:<5} {prod[1]:<25} {prod[2]:<10} {prod[3]:<10}")
    else:
        print("(нет товаров)")
    
    print("\nПОЛЬЗОВАТЕЛИ:")
    cursor.execute("SELECT id, email FROM user")
    users = cursor.fetchall()
    
    if users:
        print(f"{'ID':<5} {'Email':<30}")
        print("-" * 40)
        for user in users:
            print(f"{user[0]:<5} {user[1]:<30}")
    else:
        print("(нет пользователей)")

    print("\nПокупки:")
    cursor.execute("SELECT useremail, tovar FROM bt")
    b = cursor.fetchall()
    
    if b:
        print(f"{'useremail':<20} {'tovar':<30}")
        print("-" * 40)
        for bt in b:
            print(f"{bt[0]:<20} {bt[1]:<30}")
    else:
        print("(нет)")
    
    conn.close()
    
    print("\n" + "=" * 60)
    print(f"Всего товаров: {len(products)}, пользователей: {len(users)}")
    print("=" * 60)


if __name__ == "__main__":
    simple_view()