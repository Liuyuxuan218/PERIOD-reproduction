# CB

The CB programs were executed for three repetitions with PERIOD. The classification criterion is stated in [../README.md](../README.md). Every matched and roughly matched cell for this group is listed below.

## Matched results

| Program | Cell | Published | Measured |
|---|---|---:|---:|
| CB.stringbuffer | schedules | 163 | 163 |
| CB.aget-bug | first bug | 9 | 9 |

## Roughly matched results

| Program | Cell | Published | Measured |
|---|---|---:|---:|
| CB.aget-bug | errors | 679 | 702.7 ± 11.6 |
| CB.pbzip2 | schedules | 1626 | 1609.3 ± 200.4 |

## Distinct results

`CB.stringbuffer` agrees with Table 2 on the schedule total of 163. It records 4 error interleavings and a first bug at schedule 121, against the published values of 16 error interleavings and a first bug at schedule 12.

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

The shared settings are bug depth 3 (`-d 3`), a configured schedule budget of 10,000 (`-f 10000`), and three repetitions. The per-schedule timeout is 5 seconds except where the table gives another value. Every submitted metrics command in this group records those settings. A recorded schedule total above the configured budget is kept as measured. The workload arguments are:

| Program | Upstream path | Build | Schedule budget | Per-schedule timeout (s) | Arguments |
|---|---|---|---:|---:|---|
| `CB.aget-bug` | `evaluation/CB/aget-bug2` | `./build.sh` | 10000 | 5 | `./aget-devel/aget -l dl.txt http://www.gnu.org/licenses/gpl.txt` |
| `CB.stringbuffer` | `evaluation/CB/stringbuffer-jdk1.4` | `./build.sh` | 10000 | 5 | `./main` |
| `CB.pbzip2` | `evaluation/CB/pbzip2-0.9.4` | `./build.sh` | 10000 | 15 | `./pbzip2-0.9.4-src/pbzip2 -k -f -p3 test.tar` |

`CB.pbzip2` is the only Table 2 program whose manifest sets a per-schedule timeout, 15 seconds. Its arguments include `-k -f -p3 test.tar`; that `-f` is part of the program command, after the binary. `CB.aget-bug` uses the manifest arguments `-l dl.txt` and the URL stored there. `CB.stringbuffer` runs `./main`.

## How to rerun this group

These steps follow the image setup in [environment/README.md](../../environment/README.md). They run only this group.


The commands below use this directory by itself. Run the host commands in Ubuntu or in Ubuntu on WSL2. Docker Engine newer than 18.09.7 must be able to start a privileged container.

### Obtain this directory

On the host:

```bash
git clone https://github.com/Liuyuxuan218/PERIOD-reproduction.git
cd PERIOD-reproduction
export REPO="$(pwd)"
export GROUP="${REPO}/SCTBench reproduction/CB"
```

### Prepare the environment

On the host, download the pinned image and confirm `SCHED_DEADLINE`:

```bash
docker pull wcventure/period@sha256:8f47d8b9148f2db579627842026e722d0f205ddeab13e70ee41a8df3dbd59fbc
docker run --rm --privileged wcventure/period@sha256:8f47d8b9148f2db579627842026e722d0f205ddeab13e70ee41a8df3dbd59fbc \
  chrt -m | grep SCHED_DEADLINE
```

Prepare this group's external data directory and copy its manifest and runner. The runner writes under `/experiment-data/sctbench/CB`, which the bind mount exposes from `${SCT_DATA}/sctbench/CB`.

```bash
export SCT_DATA="${HOME}/sctbench-data"
mkdir -p "${SCT_DATA}/sctbench/CB/scripts"
cp "${GROUP}/manifest.json" "${SCT_DATA}/sctbench/CB/manifest.json"
cp "${GROUP}/scripts/run_sctbench.py" "${SCT_DATA}/sctbench/CB/scripts/run_sctbench.py"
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
mkdir -p "${SCT_DATA}/sctbench/CB/cases"
cp -a "${GROUP}/results/cases/." "${SCT_DATA}/sctbench/CB/cases/"
```

An earlier combined suite, if it is still on this machine, is at `${SCT_DATA}/sctbench/cases`. That directory is not the output path of this group's runner.

### Build and run

Inside the container, through `docker exec`:

```bash
docker exec period-sctbench python3 /experiment-data/sctbench/CB/scripts/run_sctbench.py \
  /experiment-data/sctbench/CB/manifest.json --suite
```

The runner accepts `--suite`. This group's manifest has no pilot program, so `--pilot` is not an entry point. It runs only the programs listed in this directory's manifest. There is no flag that selects a single program. Each program is built with its manifest build command and then run as `run_PDS.py -y -d 3 -f <schedule budget>` plus that program's arguments. New output is written to `${SCT_DATA}/sctbench/CB/cases/<program>/repNN/`.

### Collect the records and build the tables

On the host, copy finished external records into this directory. The command copies only programs named in this group's manifest, leaves the source tree in place, and does not replace a destination file whose bytes differ.

```bash
python3 "${GROUP}/scripts/analyze.py" --collect "${SCT_DATA}/sctbench/CB/cases"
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
