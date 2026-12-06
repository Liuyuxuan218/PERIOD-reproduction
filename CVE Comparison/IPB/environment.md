# Environment

The campaigns were executed in an Ubuntu 14.04.6 guest, which is the setting in which Pin 2.12 starts. Construction of the guest and the command for one campaign are given in [REPRODUCE.md](../REPRODUCE.md). The PERIOD image in [environment/README.md](../../environment/README.md) was used for the Table 2 measurements. The IPB campaigns used the guest below.

- QEMU with WHPX, 2 virtual CPUs, and 4 GiB of RAM.
- Kernel `3.13.0-170-generic`.
- GCC 4.8.4.
- Pin 2.12 and Maple from SCTBench commit `d59ab26ddaedcd575ffb6a1f5e9711f7d6d2d9f2`.
- Each CVE program was compiled with `-g -fno-omit-frame-pointer -pthread`.
