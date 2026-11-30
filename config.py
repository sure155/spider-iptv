# -*- coding: utf-8 -*-
"""
集中化的配置与连接池工厂。

使用 PyMySQL 替代 mysql.connector，兼容 MariaDB 10.11 的 mysql_native_password。

  DB_HOST      数据库主机（默认 127.0.0.1）
  DB_PORT      数据库端口（默认 3306）
  DB_USER      用户名（默认 iptv）
  DB_PASSWORD  密码（默认 iptv）
  DB_NAME      库名（默认 iptv）
  QUAKE_TOKEN  360 网络测绘 quake API token（默认空）

用法：
  from config import get_connection
  cnx = get_connection()
  # 使用后关闭: cnx.close()
"""
import os
import pymysql


def db_config():
    return dict(
        host=os.getenv('DB_HOST', '127.0.0.1'),
        port=int(os.getenv('DB_PORT', '3306')),
        user=os.getenv('DB_USER', 'iptv'),
        password=os.getenv('DB_PASSWORD', 'iptv'),
        database=os.getenv('DB_NAME', 'iptv'),
    )


def get_connection():
    """返回一个 PyMySQL connection。调用者须自行在 finally 中关闭: cnx.close()"""
    return pymysql.connect(**db_config())


class _SimplePool:
    """兼容 mysql.connector.pooling 的接口：只实现 get_connection()。"""
    def __init__(self, pool_size=10):
        self.pool_size = pool_size

    def get_connection(self):
        return get_connection()


def make_pool(pool_size=10):
    """返回一个连接池包装对象（兼容原 make_pool 用法）。参数可用环境变量覆盖。"""
    return _SimplePool(pool_size=pool_size)