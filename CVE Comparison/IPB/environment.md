# Environment

I ran these campaigns in an Ubuntu 14.04.6 guest so Pin 2.12 can start. The commands that build the guest and run one campaign are in [REPRODUCE.md](../REPRODUCE.md). The PERIOD Docker image in [environment/README.md](../../environment/README.md) is a separate setup. I used it for the SCTBench Table 2 runs, and I used this guest for IPB.

- QEMU with WHPX, 2 virtual CPUs, 4 GiB RAM.
- Kernel `3.13.0-170-generic`.
- GCC 4.8.4.
- Pin 2.12 and Maple from SCTBench commit `d59ab26ddaedcd575ffb6a1f5e9711f7d6d2d9f2`.
- I compiled each CVE program with `-g -fno-omit-frame-pointer -pthread`.
