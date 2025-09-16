#!/home/pablo/Spymovil/python/proyectos/venv_ml/bin/python3


from fwdlgx.repositorio.repoqueries import UserRepository
#from dependency_injector.wiring import inject, Provide
#from fwdlgx.containers.container import Container

class UserServices:

#    @inject
#    def __init__(self, repo: UserRepository = Provide[Container.user_repo]):
#        self.repo = repo

    def __init__(self, repo):
        self.repo = repo

    def leer_datos(self, dlgid='868191051472973', start_date=None, end_date=None):
        return self.repo.leer_datos(dlgid, start_date, end_date)
    
    def leer_datos_by_tag(self, dlgid='868191051472973', tag='bt12v', start_date=None, end_date=None):
        return self.repo.leer_datos_by_tag(dlgid, tag, start_date, end_date)
