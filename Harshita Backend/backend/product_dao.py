import pymysql


def get_sql_connection():
    cnx = pymysql.connect(user='root', password='W7301@jqir#',
                          host='127.0.0.1',
                          database='gs')
    return cnx


def get_all_products(db_connection):
    cursor = db_connection.cursor()
    query = ("SELECT products.product_id, products.Name, products.uom_id, products.price_per_unit, uom.uom_name "
             "FROM products "
             "INNER JOIN uom ON uom.uom_id = products.uom_id")
    cursor.execute(query)

    response = []
    for (product_id, name, uom_id, price_per_unit, uom_name) in cursor:
        response.append({
            'product_id': product_id,
            'name': name,
            'uom_id': uom_id,
            'price_per_unit': price_per_unit,
            'uom_name': uom_name
        })

    cursor.close()
    return response


def insert_new_product(db_connection, product):
    cursor = db_connection.cursor()
    query = "INSERT INTO products (name, uom_id, price_per_unit) VALUES (%s, %s, %s)"
    data = (product['product_name'], product['uom_id'], product['price_per_unit'])

    cursor.execute(query, data)
    db_connection.commit()
    cursor.close()
    return cursor.lastrowid


def delete_product(db_connection, product_id):
    cursor = db_connection.cursor()
    try:
        delete_order_details_query = "DELETE FROM order_details WHERE product_id = %s"
        cursor.execute(delete_order_details_query, (product_id,))
        delete_product_query = "DELETE FROM products WHERE product_id = %s"
        cursor.execute(delete_product_query, (product_id,))

        db_connection.commit()
    except pymysql.MySQLError as e:
        print(f"Error: {e}")
    finally:
        cursor.close()
    return cursor.lastrowid


if __name__ == '__main__':
    conn = get_sql_connection()
    print(delete_product(conn, 11))
