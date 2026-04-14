/**
 * \file
 * \brief Contains top level fpga9001 related function prototypes for
 *        adi_fpga9001.c
 *
 * FPGA9001 API Version: $ADI_FPGA9001_API_VERSION$
 */

/**
 * Copyright 2015 - 2018 Analog Devices Inc.
 * Released under the FPGA9001 API license, for more information
 * see the "LICENSE.txt" file in this zip file.
 */

#ifndef _ADI_FPGA9001_H_
#define _ADI_FPGA9001_H_
#include "adi_fpga9001_types.h"
#include "adi_adrv9001_profile_types.h"
#include "adi_fpga9001_clock_types.h"
#include "adi_fpga9001_ssi_types.h"
#include "adrv9001_zc706.h"
#include "adi_fpga9001_error.h"

#ifdef __cplusplus
extern "C" {
#endif

/**
 * \brief Get the version of the FPGA binary
 *
 * \param[in]  fpga9001      Context variable - Pointer to FPGA9001 device data structure
 * \param[out] fpgaVersion         The current version
 *
 * \returns A code indicating success (ADI_COMMON_ACT_NO_ACTION) or the required action to recover
 */
int32_t adi_fpga9001_VersionGet(adi_fpga9001_Device_t *fpga9001, adi_fpga9001_Version_t *fpgaVersion);

/**
 * \brief Initialize FPGA
 * 
 * \param[in] fpga9001                      Context variable - Pointer to FPGA9001 device data structure
 * \param[in] init                          System init config
 * \param[in] ssiCalibration                SSI delay values to set
 * \param[in] adrv9001DeviceClockDivisor    Divisor for device clock
 * 
 * \returns A code indicating success (ADI_COMMON_ACT_NO_ACTION) or the required action to recover
 */
int32_t adi_fpga9001_Initialize(adi_fpga9001_Device_t *fpga9001,
                                adi_adrv9001_Init_t *init,
                                adi_fpga9001_SsiCalibrationCfg_t *ssiCalibration,
                                adi_fpga9001_Mmcm_ClockOutput_Divisor_e adrv9001DeviceClockDivisor);

#ifdef __cplusplus
}
#endif

#endif /* _ADI_FPGA9001_H_ */