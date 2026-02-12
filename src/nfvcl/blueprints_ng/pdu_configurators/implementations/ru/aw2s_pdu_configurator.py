from pydantic import Field
from enum import Enum

from nfvcl.blueprints_ng.pdu_configurators.types.ru_pdu_configurator import RUPDUConfigurator, RUPDUUnreachableException
from nfvcl_core_models.pdu.ru import RUPDUConfigure


class AW2SRUModel(str, Enum):
    jaguar = "jaguar"
    panther = "panther"


class AW2SRUPDUConfigure(RUPDUConfigure):
    model: AW2SRUModel = Field()


class AW2SRUPDUConfigurator(RUPDUConfigurator):
    def configure(self, config: AW2SRUPDUConfigure):
        if not self.is_ru_reachable(infra=config.infra, name=config.name):
            raise RUPDUUnreachableException(
                infra=config.infra, name=config.name)
