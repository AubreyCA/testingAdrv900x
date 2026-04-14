/**
 * \file
 * \brief Template customer implementation of the FPGA9001 HAL
* 
* Copyright 2020 Analog Devices Inc.
* Released under the ADRV9001 API license, for more information
* see the "LICENSE.txt" file in this zip file.
 */

#include "hal_customer.h"

int32_t customer_adi_fpga9001_hal_register_read(void *devHalCfg, const uint32_t addr, uint32_t *data)
{
    /* Customer code goes here */
    return 0;
}

int32_t customer_adi_fpga9001_hal_register_write(void *devHalCfg, uint32_t addr, uint32_t data)
{
    /* Customer code goes here */
    return 0;
}

int32_t customer_adi_fpga9001_hal_ram_read(void *devHalCfg, const uint32_t ramAddress, uint32_t data[], uint32_t length)
{
    /* Customer code goes here */
    return 0;
}

int32_t customer_adi_fpga9001_hal_ram_write(void *devHalCfg, const uint32_t ramAddress, uint32_t data[], uint32_t length)
{
    /* Customer code goes here */
    return 0;
}

int32_t customer_adi_fpga9001_hal_SsiType_Set(void *devHalCfg, adi_fpga9001_SsiType_e ssiType)
{
    /* Customer code goes here */
    return 0;
}

int32_t customer_adi_fpga9001_hal_DmaRelativeAddress_Get(void *devHalCfg, adi_fpga9001_hal_Dma_e dma, uint32_t *addr)
{
    /* Customer code goes here */
    return 0;
}

int32_t customer_adi_fpga9001_hal_CurrentPlatform_Get(void *devHalCfg, adi_fpga9001_Platform_e *platform)
{
    /* Customer code goes here */
    return 0;
}
