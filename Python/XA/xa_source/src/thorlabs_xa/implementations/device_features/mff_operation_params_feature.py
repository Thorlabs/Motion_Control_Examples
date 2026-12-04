from thorlabs_xa.interfaces.device_features.mff_operation_params import MffOperationParams
from thorlabs_xa.native_sdks.native_functions import NativeFunctions

from thorlabs_xa.shared.params import TLMC_MffOperationParams

class MffOperationParamsFeature(MffOperationParams):

    def __init__(self, device_handle: int, native_functions: NativeFunctions) -> None:

        self.device_handle = device_handle
        self.native_functions = native_functions

    def get_mff_operation_params(self , max_wait_in_milliseconds: int) -> TLMC_MffOperationParams:
        return self.native_functions.get_mff_operation_params(self.device_handle, max_wait_in_milliseconds)

    def set_mff_operation_params(self, params: TLMC_MffOperationParams) -> None:
        self.native_functions.set_mff_operation_params(self.device_handle, params)