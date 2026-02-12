from abc import abstractmethod
from pydantic import StrictBool
from enum import Enum

from nfvcl.blueprints_ng.pdu_configurators.pdu_configurator import PDUConfigurator
from nfvcl_core_models.pdu.ru import RUPDUConfigure


class RUPDUStatus(str, Enum):
    on = "on"
    off = "off"
    error = "error"


class RUPDUException(Exception):
    def __init__(self, infra: str, name: str, reason: str = "unknown"):
        super().__init__(f"RU PDU {infra}::{name} exception: {reason}")


class RUPDUTimeoutException(RUPDUException):
    def __init__(self, infra: str, name: str):
        super().__init__(infra=infra, name=name, reason="timeout")


class RUPDUUnreachableException(RUPDUException):
    def __init__(self, infra: str, name: str):
        super().__init__(infra=infra, name=name, reason="unreachable")


class RUPDUConfigurator(PDUConfigurator):
    def ru_status(self, infra: str, name: str) -> RUPDUStatus:
        """
        Status of the RU

        :param infra: Infrastructure name
        :type infra: str
        :param name: RU PDU device name in the infrastructure
        :type name: str
        :return: The status of the RU
        :rtype: RUPDUStatus
        """
        return RUPDUStatus.error

    def is_ru_on(self, infra: str, name: str) -> StrictBool:
        """
        Determine if the RU is ON

        :param infra: Infrastructure name
        :type infra: str
        :param name: RU PDU device name in the infrastructure
        :type name: str
        :return: True if the RU PDU is ON. Otherwise, a False is returned.
        :rtype: StrictBool
        """
        status = self.ru_status(infra=infra, name=name)

        if status not in (RUPDUStatus.on, RUPDUStatus.off):
            raise RUPDUException(infra=infra, name=name)

        return status == RUPDUStatus.on

    def is_ru_reachable(self, infra: str, name: str, timeout: int = 60) -> StrictBool:
        """
        Determine if RU is reachable.

        :raise RUPDUTimeoutException: In case of timeout
        :param infra: Infrastructure name
        :type infra: str
        :param name: RU PDU device name in the infrastructure
        :type name: str
        :param timeout: Timeout in seconds
        :type timeout: int
        :return: True if the RU PDU is reachable. Otherwise, a False is returned.
        :rtype: StrictBool
        """
        return False

    def ru_on(self, infra: str, name: str, timeout: int = 60) -> StrictBool:
        """
        Switch on the RU.

        :raise RUPDUTimeoutException: In case of timeout
        :param infra: Infrastructure name
        :type infra: str
        :param name: RU PDU device name in the infrastructure
        :type name: str
        :param timeout: Timeout in seconds
        :type timeout: int
        :return: True if the RU PDU is turned on. Otherwise, a False is returned.
        :rtype: StrictBool
        """
        return False

    def ru_off(self, infra: str, name: str, timeout: int = 60) -> StrictBool:
        """
        Hard switch OFF the RU.

        :raise RUPDUTimeoutException: In case of timeout
        :param infra: Infrastructure name
        :type infra: str
        :param name: RU PDU device name in the infrastructure
        :type name: str
        :param timeout: Timeout in seconds
        :type timeout: int
        :return: True if the RU PDU is turned off. Otherwise, a False is returned.
        :rtype: StrictBool
        """
        return False

    def ru_graceful_shutdown(self, infra: str, name: str, timeout: int = 60) -> StrictBool:
        """
        Graceful shutdown of the RU.

        :raise RUPDUTimeoutException: In case of timeout
        :param infra: Infrastructure name
        :type infra: str
        :param name: RU PDU device name in the infrastructure
        :type name: str
        :param timeout: Timeout in seconds
        :type timeout: int
        :return: True if the RU PDU is shutdown. Otherwise, a False is returned.
        :rtype: StrictBool
        """
        return False

    def ru_reset(self, infra: str, name: str, timeout: int = 60) -> StrictBool:
        """
        Hard reset of the RU.

        :raise RUPDUTimeoutException: In case of timeout
        :param infra: Infrastructure name
        :type infra: str
        :param name: RU PDU device name in the infrastructure
        :type name: str
        :param timeout: Timeout in seconds
        :type timeout: int
        :return: True if the RU PDU is reset. Otherwise, a False is returned.
        :rtype: StrictBool
        """
        return False

    def ru_reboot(self, infra: str, name: str, timeout: int = 60) -> StrictBool:
        """
        Soft reboot of the RU.

        :raise RUPDUTimeoutException: In case of timeout
        :param infra: Infrastructure name
        :type infra: str
        :param name: RU PDU device name in the infrastructure
        :type name: str
        :param timeout: Timeout in seconds
        :type timeout: int
        :return: True if the RU PDU is rebooted. Otherwise, a False is returned.
        :rtype: StrictBool
        """
        return False

    @abstractmethod
    def configure(self, config: RUPDUConfigure):
        pass
