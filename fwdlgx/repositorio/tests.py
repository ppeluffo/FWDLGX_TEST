#!/home/pablo/Spymovil/python/proyectos/venv_ml/bin/python3

from fwdlgx.bdatos.bd_comms.bdqueries import BdCommsQueries
#from fwdlgx.repositorio.repoqueries import Repo
from fwdlgx.containers.container import Container

"""
def dependencies_fabric():
    bdatos = BdCommsQueries()
    repo =Repo(bdatos)
    return repo
"""


def test_leer_datos(dlgid=None, start_date=None, end_date=None):
    df = repo.leer_datos(dlgid=dlgid, start_date=start_date, end_date=end_date)
    print(f"test_leer_datos: {df.head()}")

def test_leer_datos_by_tag(dlgid=None, tag=None, start_date=None, end_date=None):
    df = repo.leer_datos_by_tag(dlgid=dlgid, tag=tag, start_date=start_date, end_date=end_date)
    print(f"test_leer_datos_by_tag: {df.head()}")

if __name__ == '__main__':

    container = Container()
    container.wire()
    repo = container.user_repo()

    #repo = dependencies_fabric()
    test_leer_datos(dlgid='868191051472973', start_date='2025-09-12', end_date='2025-09-15')
    test_leer_datos_by_tag(dlgid='868191051472973', tag='bt3v3', start_date='2025-09-12', end_date='2025-09-15')
