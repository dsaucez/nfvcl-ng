from pydantic import Field
from enum import Enum, auto

from nfvcl.blueprints_ng.pdu_configurators.types.ru_pdu_configurator import RUPDUConfigurator, RUPDUOFFException
from nfvcl_core_models.pdu.ru import RUPDUConfigure


class AW2SRUModel(Enum):
    jaguar = auto()
    panther = auto()


class AW2SRUPDUConfigure(RUPDUConfigure):
    model: AW2SRUModel = Field()


class AW2SRUPDUConfigurator(RUPDUConfigurator):
    def configure(self, config: AW2SRUPDUConfigure):
        if not self.is_pdu_on(infra=config.infra, name=config.name):
            raise RUPDUOFFException(infra=config.infra, name=config.name)
