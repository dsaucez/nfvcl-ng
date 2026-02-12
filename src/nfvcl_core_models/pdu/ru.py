from pydantic import Field

from nfvcl_common.base_model import NFVCLBaseModel


class RUPDUConfigure(NFVCLBaseModel):
    name: str = Field(..., description="name of the RU in the infrastrcuture")
    infra: str = Field(..., description="name of the infrastrcuture", examples=[
                       "r2lab"])
