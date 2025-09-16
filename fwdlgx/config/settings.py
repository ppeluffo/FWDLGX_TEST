#!/home/pablo/Spymovil/python/proyectos/venv_ml/bin/python3

import os

PGSQL_HOST_GDA = os.getenv( "PGSQL_HOST_GDA", "192.168.0.6")
PGSQL_PORT_GDA = os.getenv( "PGSQL_PORT_GDA", "5432")
PGSQL_USER_GDA = os.getenv( "PGSQL_USER_GDA", "admin")
PGSQL_PASSWD_GDA = os.getenv( "PGSQL_PASSWD_GDA", "pexco599")
PGSQL_BD_GDA = os.getenv( "PGSQL_BD_GDA", "GDA")

PGSQL_HOST_COMMS = os.getenv( "PGSQL_HOST_COMMS", "192.168.0.8")
PGSQL_PORT_COMMS = os.getenv( "PGSQL_PORT_COMMS", "5432")
PGSQL_USER_COMMS = os.getenv( "PGSQL_USER_COMMS", "admin")
PGSQL_PASSWD_COMMS = os.getenv( "PGSQL_PASSWD_COMMS", "pexco599")
PGSQL_BD_COMMS = os.getenv( "PGSQL_BD_COMMS", "bd_spcomms")

URL_GDA = f"postgresql+psycopg2://{PGSQL_USER_GDA}:{PGSQL_PASSWD_GDA}@{PGSQL_HOST_GDA}:{PGSQL_PORT_GDA}/{PGSQL_BD_GDA}"
URL_COMMS = f"postgresql+psycopg2://{PGSQL_USER_COMMS}:{PGSQL_PASSWD_COMMS}@{PGSQL_HOST_COMMS}:{PGSQL_PORT_COMMS}/{PGSQL_BD_COMMS}"


