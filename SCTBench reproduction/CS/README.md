# CS

The CS programs were executed for three repetitions with PERIOD. The criterion used to separate matched, roughly matched, and distinct cells is stated in [../README.md](../README.md). Every matched and roughly matched cell for this group is listed below.

## Matched results

| Program | Cell | Published | Measured |
|---|---|---:|---:|
| CS.reorder_3_bad | schedules, errors, first bug | 27 / 6 / 6 | 27 / 6 / 6 |
| CS.reorder_4_bad | schedules, errors, first bug | 100 / 12 / 9 | 100 / 12 / 9 |
| CS.reorder_5_bad | schedules, errors, first bug | 225 / 20 / 12 | 225 / 20 / 12 |
| CS.account_bad | schedules | 65 | 65 |
| CS.bluetooth_driver_bad | schedules; first bug | 205; 9 | 205; 9 |
| CS.carter01_bad | schedules | 42 | 42 |
| CS.deadlock01_bad | schedules | 14 | 14 |
| CS.lazy01_bad | schedules; errors | 39; 12 | 39; 12 |
| CS.reorder_10_bad | schedules; first bug | 2350; 27 | 2350; 27 |
| CS.reorder_20_bad | schedules (`L`); first bug | 10000; 39 | 10000; 39 |
| CS.stack_bad | schedules | 918 | 918 |
| CS.token_ring_bad | schedules | 232 | 232 |
| CS.twostage_100_bad | schedules (`L`) | 100000 | 100000 |
| CS.twostage_bad | schedules; first bug | 33; 4 | 33; 4 |
| CS.wronglock_3_bad | schedules; first bug | 172; 6 | 172; 6 |
| CS.wronglock_bad | schedules; first bug | 1464; 10 | 1464; 10 |

## Roughly matched results

| Program | Cell | Published | Measured |
|---|---|---:|---:|
| CS.account_bad | errors | 26 | 26.3 ± 0.6 |
| CS.reorder_10_bad | errors | 89 | 90 ± 2 |
| CS.reorder_20_bad | errors | 2870 | 2848.7 ± 30.9 |
| CS.token_ring_bad | errors | 58 | 53.3 ± 1.5 |
| CS.token_ring_bad | first bug | 2 | 2.3 ± 0.6 |
| CS.wronglock_3_bad | errors | 42 | 42.3 ± 0.6 |
| CS.wronglock_bad | errors | 210 | 217.7 ± 2.1 |
| CS.queue_bad | schedules | 998 | 975 ± 123 |
| CS.queue_bad | errors | 119 | 137.3 ± 61.4 |
| CS.stack_bad | errors | 144 | 117.7 ± 32.3 |
| CS.circular_buffer_bad | first bug | 17 | 16.7 ± 0.6 |

## Distinct results

`CS.deadlock01_bad` agrees with Table 2 on the schedule total of 14 and records 0 error interleavings, together with 6 timeout interleavings. Table 2 reports 6 buggy schedules and a first bug at schedule 3. `CS.carter01_bad` agrees on the schedule total of 42 and records 0 error interleavings, against 11 published buggy schedules and a first bug at schedule 5.

## Environment

The host and the container used for these measurements are:

| Item | Applies to | Value |
|---|---|---|
| CPU | Host | Intel Core i7-13650HX |
| Logical processors | Host | 20 (14 cores) |
| Memory visible to the experiment | Host, as reported by WSL | about 11 GiB of the host's 24 GiB |
| System and kernel | Host | WSL2, kernel 6.18.58.1-microsoft-standard-WSL2 |
| Docker Engine | Host | 29.1.3 |
| Docker image | Container | `wcventure/period@sha256:8f47d8b9148f2db579627842026e722d0f205ddeab13e70ee41a8df3dbd59fbc` |
| Operating system | Container | Ubuntu 18.04.5 LTS |
| PERIOD source commit | Container | `b6f72a7b06d01ffa7114b640312873ec2578a5ea` |
| GCC | Container | 7.5.0 |
| Clang | Container | 10.0.0 |
| LLVM | Container | 10.0.0 |
| Python used by `run_PDS.py` | Container | 3.6.9 |
| NumPy used with that Python | Container | 1.19.5 |

The host and container record is in [environment.md](environment.md). The image digest is in [image.md](image.md). Flag meanings for these runs are in [flag_semantics.md](flag_semantics.md). The upstream paths and the modification statement are in [source_metadata.txt](source_metadata.txt).

The shared settings are bug depth 3 (`-d 3`), a configured schedule budget of 10,000 (`-f 10000`), except 100,000 for `CS.twostage_100_bad`, and three repetitions. The per-schedule timeout is 5 seconds except where the table gives another value. Every submitted metrics command in this group records those settings. A recorded schedule total above the configured budget is kept as measured. The workload arguments are:

| Program | Upstream path | Build | Schedule budget | Per-schedule timeout (s) | Arguments |
|---|---|---|---:|---:|---|
| `CS.account_bad` | `evaluation/CS/account` | `./build.sh` | 10000 | 5 | `./account_bad` |
| `CS.bluetooth_driver_bad` | `evaluation/CS/bluetooth_driver` | `./build.sh` | 10000 | 5 | `./bluetooth_driver_bad` |
| `CS.carter01_bad` | `evaluation/CS/carter01` | `./build.sh` | 10000 | 5 | `./carter01_bad` |
| `CS.circular_buffer_bad` | `evaluation/CS/circular_buffer` | `./build.sh` | 10000 | 5 | `./circular_buffer_bad` |
| `CS.deadlock01_bad` | `evaluation/CS/deadlock01` | `./build.sh` | 10000 | 5 | `./deadlock01_bad` |
| `CS.lazy01_bad` | `evaluation/CS/lazy01` | `./build.sh` | 10000 | 5 | `./lazy01_bad` |
| `CS.queue_bad` | `evaluation/CS/queue` | `./build.sh` | 10000 | 5 | `./queue_bad` |
| `CS.reorder_10_bad` | `evaluation/CS/reorder_10` | `./build.sh` | 10000 | 5 | `./reorder_10_bad` |
| `CS.reorder_20_bad` | `evaluation/CS/reorder_20` | `./build.sh` | 10000 | 5 | `./reorder_20_bad` |
| `CS.reorder_3_bad` | `evaluation/CS/reorder_3` | `./build.sh` | 10000 | 5 | `./reorder_3_bad` |
| `CS.reorder_4_bad` | `evaluation/CS/reorder_4` | `./build.sh` | 10000 | 5 | `./reorder_4_bad` |
| `CS.reorder_5_bad` | `evaluation/CS/reorder_5` | `./build.sh` | 10000 | 5 | `./reorder_5_bad` |
| `CS.stack_bad` | `evaluation/CS/stack` | `./build.sh` | 10000 | 5 | `./stack_bad` |
| `CS.token_ring_bad` | `evaluation/CS/token_ring` | `./build.sh` | 10000 | 5 | `./token_ring_bad` |
| `CS.twostage_100_bad` | `evaluation/CS/twostage_100` | `./build.sh` | 100000 | 5 | `./twostage_100_bad` |
| `CS.twostage_bad` | `evaluation/CS/twostage` | `./build.sh` | 10000 | 5 | `./twostage_bad` |
| `CS.wronglock_3_bad` | `evaluation/CS/wronglock_3` | `./build.sh` | 10000 | 5 | `./wronglock_3_bad` |
| `CS.wronglock_bad` | `evaluation/CS/wronglock` | `./build.sh` | 10000 | 5 | `./wronglock_bad` |

`CS.twostage_100_bad` is the only program in this group whose configured schedule budget is 100,000. Every other CS program uses 10,000. The per-schedule timeout recorded for these programs is 5 seconds.

## How to rerun this group

These steps follow the image setup in [environment/README.md](../../environment/README.md). They run only this group.


The commands below use this directory by itself. Run the host commands in Ubuntu or in Ubuntu on WSL2. Docker Engine newer than 18.09.7 must be able to start a privileged container.

### Obtain this directory

On the host:

```bash
git clone https://github.com/Liuyuxuan218/PERIOD-reproduction.git
cd PERIOD-reproduction
export REPO="$(pwd)"
export GROUP="${REPO}/SCTBench reproduction/CS"
```

### Prepare the environment

On the host, download the pinned image and confirm `SCHED_DEADLINE`:

```bash
docker pull wcventure/period@sha256:8f47d8b9148f2db579627842026e722d0f205ddeab13e70ee41a8df3dbd59fbc
docker run --rm --privileged wcventure/period@sha256:8f47d8b9148f2db579627842026e722d0f205ddeab13e70ee41a8df3dbd59fbc \
  chrt -m | grep SCHED_DEADLINE
```

Prepare this group's external data directory and copy its manifest and runner. The runner writes under `/experiment-data/sctbench/CS`, which the bind mount exposes from `${SCT_DATA}/sctbench/CS`.

```bash
export SCT_DATA="${HOME}/sctbench-data"
mkdir -p "${SCT_DATA}/sctbench/CS/scripts"
cp "${GROUP}/manifest.json" "${SCT_DATA}/sctbench/CS/manifest.json"
cp "${GROUP}/scripts/run_sctbench.py" "${SCT_DATA}/sctbench/CS/scripts/run_sctbench.py"
```

Start the container on the host, if it is not already running:

```bash
docker run -d --privileged --name period-sctbench \
  --mount "type=bind,source=${SCT_DATA},target=/experiment-data" \
  wcventure/period@sha256:8f47d8b9148f2db579627842026e722d0f205ddeab13e70ee41a8df3dbd59fbc \
  sleep infinity
docker exec period-sctbench git -C /workdir/PERIOD rev-parse HEAD
```

The printed commit is `b6f72a7b06d01ffa7114b640312873ec2578a5ea`.

### Reuse completed repetitions

The submitted repetitions are in `"${GROUP}/results/cases"`. Copy them into the external tree before a new suite. `run_sctbench.py` leaves a repetition unchanged when its `metrics.json` already has `"valid": true`, so those runs are not repeated and their files are not overwritten.

```bash
mkdir -p "${SCT_DATA}/sctbench/CS/cases"
cp -a "${GROUP}/results/cases/." "${SCT_DATA}/sctbench/CS/cases/"
```

An earlier combined suite, if it is still on this machine, is at `${SCT_DATA}/sctbench/cases`. That directory is not the output path of this group's runner.

### Build and run

Inside the container, through `docker exec`:

```bash
docker exec period-sctbench python3 /experiment-data/sctbench/CS/scripts/run_sctbench.py \
  /experiment-data/sctbench/CS/manifest.json --suite
```

The runner accepts `--suite` and, only when the manifest contains `CS.account_bad`, `--pilot`. It runs only the programs listed in this directory's manifest. There is no flag that selects a single program. Each program is built with its manifest build command and then run as `run_PDS.py -y -d 3 -f <schedule budget>` plus that program's arguments. New output is written to `${SCT_DATA}/sctbench/CS/cases/<program>/repNN/`.

This group includes the 4-schedule pilot for `CS.account_bad`. Run it inside the container before the suite:

```bash
docker exec period-sctbench python3 /experiment-data/sctbench/CS/scripts/run_sctbench.py \
  /experiment-data/sctbench/CS/manifest.json --pilot
```

A successful pilot writes `schedules_explored` equal to 4 in `${SCT_DATA}/sctbench/CS/pilot/result.json`. The pilot directory is `cases/PILOT_account_f4`. It is not one of the Table 2 programs, and `--collect` does not copy it.

### Collect the records and build the tables

On the host, copy finished external records into this directory. The command copies only programs named in this group's manifest, leaves the source tree in place, and does not replace a destination file whose bytes differ.

```bash
python3 "${GROUP}/scripts/analyze.py" --collect "${SCT_DATA}/sctbench/CS/cases"
```

The same command accepts the original combined tree and still copies only this group:

```bash
python3 "${GROUP}/scripts/analyze.py" --collect "${SCT_DATA}/sctbench/cases"
```

Generate this group's tables from the records already stored in `results/cases`. The script locates that directory from its own path, so the current directory does not matter. It writes `results/summary.csv` and `results/per_run.csv` inside this group only.

```bash
python3 "${GROUP}/scripts/analyze.py"
```

To aggregate an external cases directory without copying it, pass that directory. Programs from other groups are ignored, and the external files stay where they are:

```bash
python3 "${GROUP}/scripts/analyze.py" "${SCT_DATA}/sctbench/cases"
```

## Relation to Table 2

The cells above are the matched, roughly matched, and distinct results for this group. The combined comparison is given in [../README.md](../README.md).
