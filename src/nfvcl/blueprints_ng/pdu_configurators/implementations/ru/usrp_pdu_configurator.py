from pydantic import Field, AnyHttpUrl
from enum import Enum, auto

from nfvcl.blueprints_ng.pdu_configurators.types.ru_pdu_configurator import RUPDUConfigurator, RUPDUOFFException
from nfvcl_core_models.pdu.ru import RUPDUConfigure


class USRPRUModel(Enum):
    n300 = auto()
    n320 = auto()
    x410 = auto()


class USRPRUPDUConfigure(RUPDUConfigure):
    model: USRPRUModel = Field()


def reboot_usrp(infra: AnyHttpUrl, name: str):
    pass


class USRPRUPDUConfigurator(RUPDUConfigurator):
    def configure(self, config: USRPRUPDUConfigure):
        if not self.is_pdu_on(infra=config.infra, name=config.name):
            raise RUPDUOFFException(infra=config.infra, name=config.name)

        # USRP n300 must be rebooted
        if config.model == USRPRUModel.n300:
            reboot_usrp(infra=config.infra, name=config.name)
