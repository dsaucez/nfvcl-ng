from abc import abstractmethod
from pydantic import AnyHttpUrl, StrictBool

from nfvcl.blueprints_ng.pdu_configurators.pdu_configurator import PDUConfigurator
from nfvcl_core_models.pdu.ru import RUPDUConfigure


class RUPDUOFFException(Exception):
    def __init__(self, infra: AnyHttpUrl, name: str):
        super().__init__(f"PDU {name} is not ON in infra {infra}")


class RUPDUConfigurator(PDUConfigurator):
    def is_pdu_on(self, infra: AnyHttpUrl, name: str) -> StrictBool:
        return False

    @abstractmethod
    def configure(self, config: RUPDUConfigure):
        pass
