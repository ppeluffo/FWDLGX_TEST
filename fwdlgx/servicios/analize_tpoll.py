#!/home/pablo/Spymovil/python/proyectos/venv_ml/bin/python3


from fwdlgx.repositorio.repoqueries import Repo
import pandas as pd


class AnalizeTpoll:

    def __init__(self, repo:Repo):
        self.repo = Repo()


    def analize_tpoll(self, dlgid=None, tag='bt12v'):
        """
        Leemos un dataframe con una columna fechadata

        """
        df = self.repo.leer_datos_by_tag(dlgid=dlgid, tag=tag)
        if df.shape[0] == 0:
            print(f"ERROR: df base vacio")
            print(f"{df.head()}")
            return
        #
        