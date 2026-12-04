from typing import List

from thorlabs_xa.interfaces.device_feature_groups.mff10x_feature_group import Mff10xFeatureGroup

from thorlabs_xa.interfaces.device_features.enable_state import EnableState
from thorlabs_xa.interfaces.device_features.end_of_move_messages_mode import EndOfMoveMessagesMode
from thorlabs_xa.interfaces.device_features.firmware_version_info import FirmwareVersionInfo
from thorlabs_xa.interfaces.device_features.hardware_info import HardwareInfo
from thorlabs_xa.interfaces.device_features.identify import Identify
from thorlabs_xa.interfaces.device_features.load_params import LoadParams
from thorlabs_xa.interfaces.device_features.mff_operation_params import MffOperationParams
from thorlabs_xa.interfaces.device_features.move import Move
from thorlabs_xa.interfaces.device_features.persist_params import PersistParams
from thorlabs_xa.interfaces.device_features.rich_response import RichResponse
from thorlabs_xa.interfaces.device_features.settings import Settings
from thorlabs_xa.interfaces.device_features.status_items import StatusItems
from thorlabs_xa.interfaces.device_features.status_mode import StatusMode
from thorlabs_xa.interfaces.device_features.status_request import StatusRequest
from thorlabs_xa.interfaces.device_features.stepper_status import StepperStatus
from thorlabs_xa.interfaces.device_features.universal_status_bits import UniversalStatusBits

from thorlabs_xa.native_sdks.native_functions import NativeFunctions
from thorlabs_xa.shared.params import TLMC_DeviceInfo

from thorlabs_xa.shared.enums import TLMC_EnableState, TLMC_EndOfMoveMessagesMode, TLMC_MoveMode, TLMC_OperatingMode, TLMC_ParameterGroupId, TLMC_SettingStringFormat, TLMC_StatusItemId, TLMC_UniversalStatusBit
from thorlabs_xa.shared.params import TLMC_FirmwareVersion, TLMC_HardwareInfo, TLMC_MffOperationParams, TLMC_RichResponse, TLMC_Setting, TLMC_StatusItem, TLMC_StepperStatus
from thorlabs_xa.shared.device import Device

class Mff10x(Device,
        EnableState,
        EndOfMoveMessagesMode,
        FirmwareVersionInfo,
        HardwareInfo,
        Identify,
        LoadParams,
        MffOperationParams,
        Move,
        PersistParams,
        RichResponse,
        Settings,
        StatusItems,
        StatusMode,
        StatusRequest,
        StepperStatus,
        UniversalStatusBits):

    def __init__(self, device_handle: int, device_info: TLMC_DeviceInfo, feature_group: Mff10xFeatureGroup, native_functions: NativeFunctions) -> None:

        super().__init__(device_handle, device_info, native_functions)

        self.feature_group = feature_group

    def get_enable_state(self, max_wait_in_milliseconds: int) -> TLMC_EnableState:

        return self.feature_group.enable_state_feature.get_enable_state(max_wait_in_milliseconds)

    def set_enable_state(self, enable_state: TLMC_EnableState) -> None:

        self.feature_group.enable_state_feature.set_enable_state(enable_state)

    def set_end_of_move_messages_mode(self, messages_mode: TLMC_EndOfMoveMessagesMode) -> None:

        self.feature_group.end_of_move_messages_mode_feature.set_end_of_move_messages_mode(messages_mode)

    def get_firmware_version_info(self, max_wait_in_milliseconds: int) -> tuple[TLMC_FirmwareVersion, TLMC_FirmwareVersion]:

        return self.feature_group.firmware_version_info_feature.get_firmware_version_info(max_wait_in_milliseconds)

    def get_hardware_info(self, max_wait_in_milliseconds: int) -> TLMC_HardwareInfo:

        return self.feature_group.hardware_info_feature.get_hardware_info(max_wait_in_milliseconds)

    def identify(self) -> None:

        self.feature_group.identify_feature.identify()

    def load_params(self) -> None:

        self.feature_group.load_params_feature.load_params()

    def get_mff_operation_params(self, max_wait_in_milliseconds: int) -> TLMC_MffOperationParams:

        return self.feature_group.mff_operation_params_feature.get_mff_operation_params(max_wait_in_milliseconds)

    def set_mff_operation_params(self, params: TLMC_MffOperationParams) -> None:

        self.feature_group.mff_operation_params_feature.set_mff_operation_params(params)

    def move(self, move_mode: TLMC_MoveMode, params: int, max_wait_in_milliseconds: int) -> None:

        self.feature_group.move_feature.move(move_mode, params, max_wait_in_milliseconds)

    def persist_params(self, parameter_group_id: TLMC_ParameterGroupId) -> None:

        self.feature_group.persist_params_feature.persist_params(parameter_group_id)

    def get_rich_response(self) -> TLMC_RichResponse:

        return self.feature_group.rich_response_feature.get_rich_response()

    def get_setting(self, settings_name: str, max_wait_in_milliseconds: int) -> TLMC_Setting:

        return self.feature_group.settings_feature.get_setting(settings_name, max_wait_in_milliseconds)

    def get_setting_discrete_values(self, settings_name: str) -> str:

        return self.feature_group.settings_feature.get_setting_discrete_values(settings_name)

    def get_settings(self, setting_string_format: TLMC_SettingStringFormat, include_read_only_items: bool) -> str:

        return self.feature_group.settings_feature.get_settings(setting_string_format, include_read_only_items)

    def get_settings_items(self) -> List[TLMC_Setting]:

        return self.feature_group.settings_feature.get_settings_items()

    def set_settings(self, settings: str) -> None:

        self.feature_group.settings_feature.set_settings(settings)

    def get_status_item(self, status_item_id: TLMC_StatusItemId) -> TLMC_StatusItem:

        return self.feature_group.status_items_feature.get_status_item(status_item_id)

    def get_status_item_count(self) -> int:

        return self.feature_group.status_items_feature.get_status_item_count()

    def get_status_items(self, start_index: int, number_of_items: int) -> List[TLMC_StatusItem]:

        return self.feature_group.status_items_feature.get_status_items(start_index, number_of_items)

    def set_status_mode(self, operating_mode: TLMC_OperatingMode) -> None:

        self.feature_group.status_mode_feature.set_status_mode(operating_mode)

    def request_status(self, max_wait_in_milliseconds: int) -> None:

        self.feature_group.status_request_feature.request_status(max_wait_in_milliseconds)

    def get_stepper_status(self, max_wait_in_milliseconds: int) -> TLMC_StepperStatus:

        return self.feature_group.stepper_status_feature.get_stepper_status(max_wait_in_milliseconds)

    def get_universal_status_bits(self, max_wait_in_milliseconds: int) -> TLMC_UniversalStatusBit:

        return self.feature_group.universal_status_bits_feature.get_universal_status_bits(max_wait_in_milliseconds)