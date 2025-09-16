#!/home/pablo/Spymovil/python/proyectos/venv_ml/bin/python3

import pandas as pd
from datetime import datetime, timedelta
from fwdlgx.bdatos.bd_comms.base_comms import engine_comms


class BdCommsQueries:

    def __init__(self):
        pass

    def exec_sql(self, sql_query):
        try:
            df = pd.read_sql_query(sql_query, con=engine_comms)
            return df
        except Exception as e:
            print( __name__, f"ERROR {e}")
            return None

    def leer_datos(self, dlgid='868191051472973', start_date=None, end_date=None):
        """
        Lee todos los datos de un datalogger dado para el intervalo de 
        fechas start/end.
        Devuelve un dataframe
        """
        if end_date is None:
            """
            Si no indico la end_date, tomo la de hoy
            """
            end_date = datetime.datetime.now().date().strftime("%Y-%m-%d")

        if start_date is None:
            """
            Si no indico la start_date, tomo 1 dia antes de la end_date
            """
            t1 = datetime.strptime(end_date, "%Y-%m-%d")
            t2 = t1 - timedelta(days=1)
            start_date = t2.strftime("%Y-%m-%d")

        sql_query = f"""
            SELECT * FROM public.historica
            WHERE equipo = '{dlgid}' 
            AND fechadata >= '{start_date}'
            AND fechadata <= '{end_date}'
            ORDER BY fechadata
            """
        #print(f"DEBUG: SQL = {sql_query}")
        
        return self.exec_sql(sql_query)

    def leer_datos_by_tag(self, dlgid='868191051472973', tag=None, start_date=None, end_date=None):
        """
        Lee todos los datos de un datalogger dado para el intervalo de 
        fechas start/end.
        Devuelve un dataframe
        """
        if end_date is None:
            """
            Si no indico la end_date, tomo la de hoy
            """
            end_date = datetime.datetime.now().date().strftime("%Y-%m-%d")

        if start_date is None:
            """
            Si no indico la start_date, tomo 1 dia antes de la end_date
            """
            t1 = datetime.strptime(end_date, "%Y-%m-%d")
            t2 = t1 - timedelta(days=1)
            start_date = t2.strftime("%Y-%m-%d")

        sql_query = f"""
            SELECT * FROM public.historica
            WHERE equipo = '{dlgid}' 
            AND tag = '{tag}'
            AND fechadata >= '{start_date}'
            AND fechadata <= '{end_date}'
            ORDER BY fechadata
            """
        #print(f"DEBUG: SQL = {sql_query}")
        
        return self.exec_sql(sql_query)

        