# Environment

I ran the campaigns in a guest I created for this task. The commands that build that guest and run one campaign are in [REPRODUCE.md](../REPRODUCE.md). Pin 2.12 runs in that guest. The Docker image in [environment/README.md](../../environment/README.md) is the PERIOD image, and I did not use it for these campaigns.

## Guest

- QEMU 11.1.0 on Windows, accelerator WHPX, 2 virtual CPUs, 4 GiB RAM.
- Ubuntu 14.04 cloud image, kernel `3.13.0-170-generic`.
- Pin 2.12 from SCTBench commit `d59ab26ddaedcd575ffb6a1f5e9711f7d6d2d9f2`, which vendors that kit. Pin 2.12's own notes list Ubuntu 12.04 among the tested systems and withdraw support only for kernel 2.4. They do not claim support for kernel 6.18. On this 3.13 kernel, `pin.sh -injection child -- /bin/echo` printed `pin-ok`. The 32-bit Pin launcher needed `libc6-i386`. Inside this guest, `/proc/sys/kernel/yama/ptrace_scope` was set to 0 because Pin's parent-injection mode requires it. The host's ptrace setting was not changed.
- I built Maple in that tree with `make compiletype=release`. The scheduler binary is `maple/build-release/systematic_controller.so`.
- I used GCC 4.8 from Ubuntu 14.04. I compiled the CVE sources with `-g -fno-omit-frame-pointer -pthread`, not with PERIOD's `build.sh`.

## Host inspection

- My WSL kernel is `6.18.58.1-microsoft-standard-WSL2`. I did not run Pin 2.12 there.
- Docker is installed in WSL, but I am not in the `docker` group and `sudo` asks me for a password. Docker would still use kernel 6.18.
- No VirtualBox or VMware installation was found. QEMU is at `C:\Program Files\qemu\qemu-system-x86_64.exe`.

## Earlier record that was not reused

The RQ3 submission describes Maple/PIN 2.12 on kernel `3.16.0-77` in a VirtualBox guest. That guest is not on my machine. I do not use its overhead timings as detection results.
