#!/home/pablo/Spymovil/python/proyectos/venv_ml/bin/python3


from abc import ABC, abstractmethod

class InterfaseCommsQueries(ABC):

    @abstractmethod
    def leer_datos(self, dlgid, start_date, end_date):
        pass

    @abstractmethod
    def leer_datos_by_tag(self, dlgid, tag, start_date, end_date):
        pass
    
