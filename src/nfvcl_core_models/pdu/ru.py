from pydantic import Field, AnyHttpUrl

from nfvcl_common.base_model import NFVCLBaseModel


class RUPDUConfigure(NFVCLBaseModel):
    name: str = Field()
    infra: AnyHttpUrl = Field()
