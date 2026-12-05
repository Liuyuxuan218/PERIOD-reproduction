# 共用实验环境 E1

Windows/WSL 与 Vagrant 控制 VirtualBox VM（2 vCPU、2 GB），外层 Ubuntu 14.04，内核 Linux 3.16.0-77-generic；通过 chroot 使用 Ubuntu 18.04.5 工具用户空间。正式运行不是每程序一个 Docker 容器。

Clang 10；Maple/PIN 2.12；protobuf 2.5；PERIOD commit `b6f72a7b06d01ffa7114b640312873ec2578a5ea`；kvm-clock / CLOCK_MONOTONIC。

`cpu=0` 参数不等于实际绑核，不能声称 CPU0/FIFO 已生效。各程序输入、应用线程数和 PCT 参数见程序目录 `environment.json`。

原始详细清单：[环境汇总](results/nine-programs/environment-manifests.json)。脚本保留原始历史路径，目录整理不意味着全新环境复现已经验证。
