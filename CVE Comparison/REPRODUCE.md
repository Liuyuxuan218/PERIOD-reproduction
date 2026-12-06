# Reproduction of the CVE Comparison

IPB and PCT were executed with the Maple and Pin 2.12 schedulers in SCTBench. Those campaigns require the Ubuntu 14.04 guest specified below. The container documented in [environment/README.md](../environment/README.md) is the environment used for the PERIOD image and for the Table 2 measurements.

The guest was Ubuntu 14.04.6, kernel `3.13.0-170-generic`, GCC 4.8.4, under QEMU with WHPX, with Pin 2.12 from SCTBench commit `d59ab26ddaedcd575ffb6a1f5e9711f7d6d2d9f2`.

## 1. Create the guest

Install QEMU with the WHPX accelerator. Download the Ubuntu 14.04 cloud image:

```text
https://cloud-images.ubuntu.com/trusty/current/trusty-server-cloudimg-amd64-disk1.img
```

Create a qcow2 overlay of at least 20 GB, and boot the guest with 2 CPUs and 4 GB of RAM. Forward host port 2222 to guest port 22. The invocation used for these campaigns is:

```text
qemu-system-x86_64 -machine q35,accel=whpx -cpu qemu64 -m 4096 -smp 2 ^
  -drive file=guest.qcow2,if=virtio,format=qcow2 ^
  -netdev user,id=n,hostfwd=tcp::2222-:22 ^
  -device virtio-net-pci,netdev=n -display none
```

Inside the guest, point apt at `archive.ubuntu.com` and `security.ubuntu.com` for `trusty`, `trusty-updates`, and `trusty-security`. Then install the build tools and the 32-bit library the Pin launcher needs:

```bash
sudo apt-get update
sudo apt-get install -y build-essential git python libc6-i386
```

`gcc --version` should report 4.8.4.

## 2. Build SCTBench

```bash
git clone https://github.com/mc-imperial/sctbench.git
cd sctbench
git checkout d59ab26ddaedcd575ffb6a1f5e9711f7d6d2d9f2
cd maple && make compiletype=release
```

Check that Pin starts:

```bash
export PIN_HOME=$HOME/sctbench/pin
export MAPLE_HOME=$HOME/sctbench/maple
export PYTHONPATH=$MAPLE_HOME/script
echo 0 | sudo tee /proc/sys/kernel/yama/ptrace_scope
$PIN_HOME/pin.sh -injection child -- /bin/echo
```

A successful start prints `pin-ok`. The `ptrace_scope` setting above applies only inside this guest.

## 3. Compile one CVE and run IPB

Take the source from `evaluation/ConVul-CVE-Benchmarks/` in https://github.com/wcventure/PERIOD. For CVE-2009-3547:

```bash
g++ -g -fno-omit-frame-pointer -pthread -o target 2009-3547.cpp
```

PERIOD's `build.sh` is not used. From a fresh work directory that contains `target`, one race profile is run, followed by one preemption bound. The environment passed to `maple/script/maple/runner.py` is `PIN_HOME`, `MAPLE_HOME`, `PYTHONPATH`, `output=""`, `pb=1`, `delay_bound=0`, `timeout=120`, and `cpu=0`.

- Race profile: `mode=race`, `limit=1`. This execution is excluded from the schedule count.
- One IPB bound: `mode=chess`, `limit=10000`, `bound=0`. Repeat with `bound` from 0 through 5 for a full campaign. Each bound starts with a new `search.db`.

A completed bound log contains `finished execution` lines and ends with `runner_exit`. `ERROR: signal 11` is the event counted as a buggy schedule.

## 4. Run PCT

Use the same binary and a fresh work directory.

- `mode=pct`
- `limit=10000`
- `bug_depth=5`
- `max_threads` equal to the number of `HandleThreadStart` lines in the race profile. For CVE-2009-3547 that number is 3.
- `max_steps=64` for CVE-2009-3547. A one-schedule probe printed `PCT NUM STEPS: 7`, and the campaign setting is at least 64.
- One seed per campaign. The ten seeds are `202611231` through `202611240`, with `start_index=0`.

A finished PCT log contains `finished execution 10000` and `runner_exit`.

## 5. Records retained in this directory

The ten campaigns are already stored and can be inspected without reconstructing the guest.

- IPB: `IPB/results/cases/<CVE>/repNN/metrics.json`
- PCT: `PCT/results/cases/<CVE>/repNN/metrics.json`

The comparison with Table 1 is given in [results.md](results.md).
