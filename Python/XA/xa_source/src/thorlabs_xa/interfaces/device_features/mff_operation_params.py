from typing import Protocol, runtime_checkable

from thorlabs_xa.shared.params import TLMC_MffOperationParams

@runtime_checkable
class MffOperationParams(Protocol):

    def get_mff_operation_params(self , max_wait_in_milliseconds: int) -> TLMC_MffOperationParams:...

    def set_mff_operation_params(self, params: TLMC_MffOperationParams) -> None:...