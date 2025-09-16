#!/home/pablo/Spymovil/python/proyectos/venv_ml/bin/python3


from fwdlgx.bdatos.bd_comms.bdqueries import BdCommsQueries

def dependencies_fabric():
    bd_comms = BdCommsQueries()
    return bd_comms

def test_leer_datos(dlgid=None, start_date=None, end_date=None):
    df = bd_comms.leer_datos(dlgid=dlgid, start_date=start_date, end_date=end_date)
    print(f"test_leer_datos: {df.head()}")

def test_leer_datos_by_tag(dlgid=None, tag=None, start_date=None, end_date=None):
    df = bd_comms.leer_datos_by_tag(dlgid=dlgid, tag=tag, start_date=start_date, end_date=end_date)
    print(f"test_leer_datos_by_tag: {df.head()}")

if __name__ == '__main__':

    bd_comms = dependencies_fabric()
    test_leer_datos(dlgid='868191051472973', start_date='2025-09-12', end_date='2025-09-15')
    test_leer_datos_by_tag(dlgid='868191051472973', tag='bt3v3', start_date='2025-09-12', end_date='2025-09-15')
