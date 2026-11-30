# -*- coding: utf-8 -*-
"""
集中化的配置与连接池工厂。

各脚本原先各自硬编码了一份 MySQLConnectionPool（同样的 host/user/pass），
这里统一收敛到一个入口，支持用环境变量覆盖，默认值与原项目一致（行为不变）：

  DB_HOST      数据库主机（默认 192.168.199.119）
  DB_PORT      数据库端口（默认 3306）
  DB_USER      用户名（默认 iptv）
  DB_PASSWORD  密码（默认 iptv）
  DB_NAME      库名（默认 iptv）
  QUAKE_TOKEN  360 网络测绘 quake API token（默认空）

用法：
  from config import make_pool
  connection_pool = make_pool(pool_size=10)
"""
import os

import mysql.connector.pooling


def db_config():
    return dict(
        host=os.getenv('DB_HOST', '192.168.199.119'),
        port=int(os.getenv('DB_PORT', '3306')),
        user=os.getenv('DB_USER', 'iptv'),
        password=os.getenv('DB_PASSWORD', 'iptv'),
        database=os.getenv('DB_NAME', 'iptv'),
    )


def make_pool(pool_size=10):
    """返回一个 MySQL 连接池，参数可用环境变量覆盖，默认值保持项目原行为。"""
    return mysql.connector.pooling.MySQLConnectionPool(
        pool_name="iptv_pool",
        pool_size=pool_size,
        **db_config(),
    )


def quake_token():
    return os.getenv('QUAKE_TOKEN', '')
