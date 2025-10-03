import pymysql  # This is the correct import

__cnx = None

def get_sql_connection():
    global __cnx

    if __cnx is None:
        __cnx = pymysql.connect(user='root', password='W7301@jqir#',
                                 host='127.0.0.1',
                                 database='gs')
    return __cnx
