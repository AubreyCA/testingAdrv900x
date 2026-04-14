#!/usr/bin/python3
# Copyright 2023(c) Analog Devices, Inc.
#
# All rights reserved.
#
# Redistribution and use in source and binary forms, with or without modification,
# are permitted provided that the following conditions are met:
#     - Redistributions of source code must retain the above copyright
#       notice, this list of conditions and the following disclaimer.
#     - Redistributions in binary form must reproduce the above copyright
#       notice, this list of conditions and the following disclaimer in
#       the documentation and/or other materials provided with the
#       distribution.
#     - Neither the name of Analog Devices, Inc. nor the names of its
#       contributors may be used to endorse or promote products derived
#       from this software without specific prior written permission.
#     - The use of this software may or may not infringe the patent rights
#       of one or more patent holders.  This license does not release you
#       from the requirement that you obtain separate licenses from these
#       patent holders to use this software.
#     - Use of the software either in source or binary form, must be run
#       on or directly connected to an Analog Devices Inc. component.
#
# THIS SOFTWARE IS PROVIDED BY ANALOG DEVICES "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES,
# INCLUDING, BUT NOT LIMITED TO, NON-INFRINGEMENT, MERCHANTABILITY AND FITNESS FOR A
# PARTICULAR PURPOSE ARE DISCLAIMED.
#
# IN NO EVENT SHALL ANALOG DEVICES BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL,
# EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, INTELLECTUAL PROPERTY
# RIGHTS, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR
# BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT,
# STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF
# THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

import matplotlib.pyplot as plt
import csv
import os
import sys
import numpy as np

SAMPLE_RATE_HZ = 1.92e6


def load_channel(csvpath):
    y = []
    with open(csvpath, "r") as file:
        csvreader = csv.reader(file)
        for row in csvreader:
            for item in row:
                val = int(item, 0)  # supports decimal and hex
                if val > 32767:
                    val -= 65536
                y.append(val)
    return np.array(y, dtype=np.float64)


def main():
    if len(sys.argv) != 2:
        print("Usage: python plot.py <num_channels>")
        return

    try:
        num_channels = int(sys.argv[1])
    except ValueError:
        print("Error: Invalid number format for <num_channels>")
        return

    if num_channels % 2 != 0:
        print("Error: num_channels must be even (I/Q pairs).")
        return

    num_rx = num_channels // 2

    fig, axs = plt.subplots(num_rx, 2, figsize=(12, 3 * num_rx), squeeze=False)

    for rx in range(num_rx):
        i_path = os.path.join(os.getcwd(), f"capture_ch{2 * rx + 1}.csv")
        q_path = os.path.join(os.getcwd(), f"capture_ch{2 * rx + 2}.csv")

        i_data = load_channel(i_path)
        q_data = load_channel(q_path)

        if len(i_data) == 0 or len(q_data) == 0:
            print(f"Warning: empty file for rx{rx + 1}")
            continue

        n = min(len(i_data), len(q_data))
        i_data = i_data[:n]
        q_data = q_data[:n]

        iq = i_data + 1j * q_data

        # Time-domain plot
        x = np.arange(n)
        ax_time = axs[rx][0]
        ax_time.plot(x, i_data, label="I")
        ax_time.plot(x, q_data, label="Q")
        ax_time.set_title(f"rx{rx + 1} - Time Domain")
        ax_time.set_xlabel("Sample")
        ax_time.set_ylabel("Amplitude")
        ax_time.grid(True)
        ax_time.legend()

        # Complex FFT of I + jQ
        window = np.hanning(n)
        iq_win = iq * window

        fft_vals = np.fft.fftshift(np.fft.fft(iq_win))
        fft_mag = np.abs(fft_vals) / np.sum(window)
        fft_mag_db = 20 * np.log10(fft_mag + 1e-12)

        freq = np.fft.fftshift(np.fft.fftfreq(n, d=1.0 / SAMPLE_RATE_HZ))

        ax_fft = axs[rx][1]
        ax_fft.plot(freq / 1e6, fft_mag_db)
        ax_fft.set_title(f"rx{rx + 1} - Combined IQ FFT")
        ax_fft.set_xlabel("Frequency (MHz)")
        ax_fft.set_ylabel("Magnitude (dB)")
        ax_fft.grid(True)

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()