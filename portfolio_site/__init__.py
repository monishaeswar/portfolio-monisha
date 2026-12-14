# Use PyMySQL (pure Python) as the MySQL driver so no C compiler is needed on Windows.
try:
    import pymysql

    pymysql.version_info = (2, 2, 1, "final", 0)  # satisfies Django's version check
    pymysql.install_as_MySQLdb()
except ImportError:  # fine when using SQLite
    pass
