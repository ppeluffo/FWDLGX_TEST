#!/home/pablo/Spymovil/python/proyectos/venv_ml/bin/python3


class UserRepository:

    def __init__(self, bd_comms):
        self.bd_comms = bd_comms

    def leer_datos(self, dlgid='868191051472973', start_date=None, end_date=None):
        return self.bd_comms.leer_datos(dlgid, start_date, end_date)
    
    def leer_datos_by_tag(self, dlgid='868191051472973', tag='bt12v', start_date=None, end_date=None):
        return self.bd_comms.leer_datos_by_tag(dlgid, tag, start_date, end_date)
