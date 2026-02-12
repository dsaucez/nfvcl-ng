from pydantic import Field
from enum import Enum

from nfvcl.blueprints_ng.pdu_configurators.types.ru_pdu_configurator import RUPDUConfigurator, RUPDUUnreachableException
from nfvcl_core_models.pdu.ru import RUPDUConfigure


class USRPRUModel(str, Enum):
    n300 = "n300"
    n320 = "n320"
    x410 = "x410"


class USRPRUPDUConfigure(RUPDUConfigure):
    model: USRPRUModel = Field()


class USRPRUPDUConfigurator(RUPDUConfigurator):
    def configure(self, config: USRPRUPDUConfigure):
        if not self.is_ru_reachable(infra=config.infra, name=config.name):
            raise RUPDUUnreachableException(
                infra=config.infra, name=config.name)

        # USRP n300 must be rebooted
        if config.model == USRPRUModel.n300:
            self.ru_reboot(infra=config.infra, name=config.name)
