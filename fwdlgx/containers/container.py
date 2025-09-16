#!/home/pablo/Spymovil/python/proyectos/venv_ml/bin/python3

from dependency_injector import containers, providers

from fwdlgx.bdatos.bd_comms.bdqueries import BdCommsQueries
from fwdlgx.repositorio.repoqueries import UserRepository
#from fwdlgx.servicios.userservices import UserServices

class Container(containers.DeclarativeContainer):

#    wiring_config = containers.WiringConfiguration(
#        modules=["fwdlgx.repositorio.repoqueries"]  
#    )

    user_bdatos = providers.Singleton(BdCommsQueries)
    user_repo = providers.Factory(UserRepository, bd_comms=user_bdatos)
    #user_services = providers.Factory(UserServices, user_repo)



