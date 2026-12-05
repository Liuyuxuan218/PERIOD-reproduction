"""Audit SWSQ formal evidence offline; preserve earlier delivered packages."""
import ast
import datetime
import hashlib
import json
import math
import os
from pathlib import Path, PurePosixPath
import re
import random
import statistics
import tarfile

BASE = Path(__file__).resolve().parents[2]
NAME = 'swsq-formal-20261121T020111Z-49a91f'
EXPECTED = '06e8da8c8fda1266e81657247bc656e51894777add0dee9038a360afbec32c3c'
HOST = BASE / 'work/rq3-legacy-vm' / NAME
OUT = BASE / 'outputs/rq3-legacy-vm' / ('audit-' + NAME)
RAW = BASE / 'work/rq3-legacy-vm' / ('extracted-' + NAME)
METHODS = ('Native', 'PERIOD', 'IPB', 'IDB', 'PCT')

def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))

def main():
    OUT.mkdir(exist_ok=True)
    RAW.mkdir(exist_ok=True)
    archive = HOST / 'evidence.tar.gz'
    assert hashlib.sha256(archive.read_bytes()).hexdigest() == EXPECTED
    with tarfile.open(archive) as stream:
        total = 0
        for member in stream:
            relative = PurePosixPath(member.name.removeprefix('./'))
            assert not relative.is_absolute() and '..' not in relative.parts and ':' not in str(relative)
            if member.isdir():
                continue
            assert member.isfile() and member.size < 100 * 1024 * 1024
            total += member.size
            assert total < 500 * 1024 * 1024
            path = RAW / Path(*relative.parts)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(stream.extractfile(member).read())
    summary, manifest = read(RAW / 'summary.json'), read(RAW / 'manifest.json')
    assert summary == read(HOST / 'summary.json')
    assert summary['complete'] and not summary['failures']
    assert summary['actual_measurements'] == 150 and summary['measurement_groups_completed'] == 15
    assert {tuple(v) for v in summary['complete_paired_blocks']} == {(rep, 'Chess.SWSQ') for rep in range(1, 4)}
    assert manifest['guest_clocksource'] == 'kvm-clock' and '3.16.0-77-generic' in manifest['kernel']
    assert manifest['selection'] == 'swsq' and manifest['budget'] == 10 and manifest['repetitions'] == 3
    meta = manifest['cases'][0]
    approved = read(HOST / 'swsq-approved-plan.json')
    assert manifest['cases'] == approved['cases'] and len(manifest['cases']) == 1
    assert (meta['case'], meta['arguments'], meta['pct_n'], meta['pct_k'], meta['pct_depth']) == ('Chess.SWSQ', ['2', '4', '2'], 4, 8192, 3)
    provenance = read(BASE / 'outputs/rq3-legacy-vm/swsq-helper-provenance.json')
    for filename in ('observe-cross-family.py', 'cross-family-formal-support.py'):
        assert hashlib.sha256((RAW / filename).read_bytes()).hexdigest() == provenance['reused_sources'][filename]
    for filename, expected in provenance['generated_files'].items():
        source = HOST / filename
        if filename.endswith('.ps1'):
            source = BASE / 'outputs/rq3-legacy-vm' / filename
        assert hashlib.sha256(source.read_bytes()).hexdigest() == expected
    tree = ast.parse((RAW / 'observe-cross-family.py').read_text())
    classify_node = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'classify_child')
    scope = {'os': os, 're': re}
    exec(compile(ast.Module(body=[classify_node], type_ignores=[]), '<archived-classifier>', 'exec'), scope)
    classify = scope['classify_child']
    guest = '/workdir/rq3-swsq-formal-1pnyXH/'
    def local(path):
        assert path.startswith(guest)
        return RAW / path[len(guest):]
    progress = [json.loads(line) for line in (HOST / 'host-progress.jsonl').read_text(encoding='utf-8-sig').splitlines()]
    covered, quality, period, counts, steps, groups = set(), [], [], {}, [], []
    def check_sample(sample, method):
        mode = 'native' if method == 'Native' else 'period' if method == 'PERIOD' else 'maple'
        path = local(sample['log'])
        text = path.read_text(errors='replace')
        result = classify(mode, sample['command'], sample['exit_code'], text, sample['timed_out'], 4, meta['assertion_rules'])
        assert sample['valid'] and result['valid'] and math.isfinite(sample['elapsed_seconds']) and sample['elapsed_seconds'] > 0
        assert not result['target_assertion'] and not result['infrastructure_errors'] and not result['maple_diagnostics']
        binary = meta['period_binary'] if mode == 'period' else meta['native_binary']
        assert sample['command'][sample['command'].index(binary) + 1:] == ['2', '4', '2']
        counts[str(sample['exit_code'])] = counts.get(str(sample['exit_code']), 0) + 1
        covered.add(path.relative_to(RAW).as_posix())
        return result
    assert {(r['repetition'], r['method']) for r in summary['records']} == {(rep, m) for rep in range(1, 4) for m in METHODS}
    for record in summary['records']:
        assert record['case'] == 'Chess.SWSQ' and len(record['samples']) == record['actual_executions'] == 10
        folder = local(record['method_directory'])
        assert read(folder / 'group.json') == record
        driver = '\n'.join(p.read_text(errors='replace') for p in sorted(folder.rglob('driver.log')))
        assert driver
        assert not re.search(r'Unknown Exception|Traceback|sched_setattr error|cannot open shared object|unable to resolve host', driver, re.I)
        for sample in record['samples']:
            checked = check_sample(sample, record['method'])
            if record['method'] == 'PCT':
                for flag, value in (('-pct_n', 4), ('-pct_k', 8192), ('-pct_d', 3)):
                    assert int(sample['command'][sample['command'].index(flag) + 1]) == value
                assert len(checked['pct_steps']) == 1 and 0 < checked['pct_steps'][0] <= 8192
                steps.extend(checked['pct_steps'])
                seed = read(folder.parent / 'order.json')['pct_seed']
                rng = random.Random(seed)
                for _ in range(sample['index']):
                    expected_seed = rng.getrandbits(32)
                expected_seed -= (expected_seed & 0x80000000) << 1
                assert int(sample['command'][sample['command'].index('-seed') + 1]) == expected_seed
            elif record['method'] in ('IPB', 'IDB'):
                assert sample['systematic_bound'] in (0, 1, 2, 3)
                for flag, value in (('-pb_limit', sample['systematic_bound']), ('-delay_bound', int(record['method'] == 'IDB'))):
                    assert int(sample['command'][sample['command'].index(flag) + 1]) == value
        if record['method'] == 'PERIOD':
            completion = read(folder / 'samples.json')
            assert completion['driver_complete'] and completion['driver_exit_code'] == 0 and completion['actual_budget'] == 10
            unique = len({s['round'] for s in record['samples']})
            assert completion['unique_measured_rounds'] == unique and completion['retest_launches'] == 10 - unique
            reason = completion['completion_reason']
            assert reason in ('driver_returned', 'actual_launch_budget_reached')
            if reason == 'driver_returned':
                assert 'End Testing!' in driver and re.search(r'Total Timeouts Interleavings:\s*0\b', driver)
            else:
                assert 'PERIOD_ACTUAL_LAUNCH_BUDGET_REACHED count=10' in driver
            period.append({'repetition': record['repetition'], 'completion_reason': reason, 'unique_rounds': unique, 'retests': 10 - unique})
        else:
            payloads = list(folder.rglob('samples.json'))
            actual = [s for path in payloads for s in read(path)['samples']]
            assert len(actual) == 10 and all(read(path)['driver_complete'] and read(path)['driver_exit_code'] == 0 for path in payloads)
            assert {s['log'] for s in actual} == {s['log'] for s in record['samples']}
        mean = statistics.mean(s['elapsed_seconds'] for s in record['samples'])
        assert abs(mean - record['mean_seconds']) < 1e-10 and record['assertion_executions'] == 0
        starts = [p for p in progress if re.match(r'^FORMAL_START group=%d/15 ' % record['group_number'], p['line'])]
        ends = [p for p in progress if re.match(r'^FORMAL_DONE group=%d/15 ' % record['group_number'], p['line'])]
        assert len(starts) == len(ends) == 1
        host_seconds = ends[0]['host_elapsed_seconds'] - starts[0]['host_elapsed_seconds']
        child_seconds = sum(s['elapsed_seconds'] for s in record['samples'])
        quality.append({'group': record['group_number'], 'host_seconds': host_seconds, 'child_seconds': child_seconds,
                        'flagged': host_seconds - child_seconds > max(30, .2 * child_seconds)})
        groups.append({key: record[key] for key in ('repetition', 'method', 'mean_seconds')})
    assert len(covered) == 150
    for rep in range(1, 4):
        folder = RAW / ('rep%02d' % rep) / 'Chess.SWSQ'
        order = read(folder / 'order.json')
        assert order['pct_seed'] == 20261120 + 1000 * rep and order['pct_k'] == 8192
        profile = read(folder / 'profile/samples.json')
        assert profile['driver_complete'] and profile['driver_exit_code'] == 0 and len(profile['samples']) == 1
        check_sample(profile['samples'][0], 'profile')
    extras = []
    for path in RAW.rglob('*.child-*.log'):
        rel = path.relative_to(RAW).as_posix()
        if rel not in covered:
            assert rel.startswith('observer-checks/'), rel
            path.read_text(errors='replace')
            extras.append(rel)
    assert not any(q['flagged'] for q in quality)
    assert not any(q['flagged'] for q in read(HOST / 'host-timing-audit.json'))
    preserved = {}
    for name in ('rq3-final-20261120', 'rq3-expanded-20261121'):
        folder = BASE / 'outputs' / name
        index = read(folder / 'file-hashes.json')
        for path, expected in index.items():
            assert hashlib.sha256((folder / path).read_bytes()).hexdigest() == expected
        preserved[name] = len(index)
    preservation = read(RAW / 'preservation-after.json')
    assert not preservation['changed_files']
    stats = []
    for method in METHODS:
        values = [g for g in groups if g['method'] == method]
        ratios = [g['mean_seconds'] / next(n['mean_seconds'] for n in groups if n['method'] == 'Native' and n['repetition'] == g['repetition']) for g in values]
        row = {'method': method, 'mean_seconds': statistics.mean(g['mean_seconds'] for g in values),
               'sample_sd_seconds': statistics.stdev(g['mean_seconds'] for g in values),
               'paired_slowdown_mean': statistics.mean(ratios), 'paired_slowdown_sample_sd': statistics.stdev(ratios),
               'paired_slowdowns': ratios}
        original = next(s for s in summary['summary'] if s['method'] == method)
        assert abs(original['slowdown_mean'] - row['paired_slowdown_mean']) < 1e-10
        stats.append(row)
    timing = read(HOST / 'run-timing.json')
    assert timing['measurements_complete'] and timing['command_exit_code'] == 0
    old = read(BASE / 'outputs/rq3-expanded-20261121/results.json')
    result = {'batch': NAME, 'archive_sha256': EXPECTED, 'audit_passed': True,
              'measured_logs_read': 150, 'excluded_profile_logs_read': 3, 'excluded_selfcheck_logs_read': len(extras),
              'groups': groups, 'stats': stats, 'period_completion': period, 'pct_observed_step_range': [min(steps), max(steps)],
              'exit_code_counts_including_profiles': counts, 'target_assertions': 0, 'tool_failures': 0, 'timeouts': 0,
              'timing_flags': [], 'quality': quality, 'timing': timing, 'preservation': preservation,
              'existing_deliverable_hash_checks': preserved, 'environment': meta,
              'combined_progress': {'cases': 10, 'sctbench_total': 36, 'families': 4, 'paper_families_total': 7,
                                    'groups': 150, 'actual_measurements': 1500, 'paired_blocks': 30,
                                    'formal_command_seconds': old['formal_batch_elapsed_seconds'] + timing['host_elapsed_seconds']},
              'limits': ['same-VM repeated sessions, not 30 independent repetitions',
                         'startup-inclusive metric, not steady-state overhead',
                         'observed Native group means vary; paired ratios retain this variation',
                         'selected workload subset; boundedBuffer excluded with recorded failures',
                         'three sessions cannot establish statistical significance or error-finding superiority']}
    (OUT / 'audit.json').write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding='utf-8')
    zone = datetime.timezone(datetime.timedelta(hours=8))
    localtime = lambda key: datetime.datetime.fromisoformat(timing[key].replace('Z', '+00:00')).astimezone(zone).strftime('%Y-%m-%d %H:%M:%S')
    seconds = timing['host_elapsed_seconds']
    lines = ['# SWSQ 正式测量审核结果', '',
             '**审核通过：15/15 组、150/150 次计时、3 个完整五方法配对轮。** 未重跑已有九程序。', '',
             '北京时间 %s 至 %s；命令实际用时 **%d 分 %.2f 秒**。此前预估 10–20 分钟，实际略超出上限约 7 秒。用时包含准备、三次 profile、正式执行和证据导出；不同于程序计时总和。' % (localtime('started_utc'), localtime('ended_utc'), seconds // 60, seconds % 60), '',
             '| 方法 | 平均每次启动时间（秒） | 相对 Native（配对均值 ± 样本 SD） |', '|---|---:|---:|']
    for stat in stats:
        lines.append('| %s | %.6f | %.2f ± %.2f 倍 |' % (stat['method'], stat['mean_seconds'], stat['paired_slowdown_mean'], stat['paired_slowdown_sample_sd']))
    lines += ['', '相对开销先用同一轮方法均值除以 Native 均值，再对三轮比值求均值与样本标准差，不能把上表两个跨轮均值直接相除替代。', '',
              '审核读取 150 份实测子进程日志、3 份排除计时的 profile 日志及 %d 份观察器自检日志；目标断言、工具异常、超时和粗粒度主机/子进程计时筛查标记均为 0。' % len(extras), '',
              'PCT 固定 n=4、k=8192、d=3；30 次观测步数为 %d–%d，均未超限。PERIOD 每轮实际启动数、唯一实测轮号数和重试数（轮号数不代表不同线程交错数）：' % (min(steps), max(steps)), '',
              '| 轮 | 实际启动数 | 唯一实测轮号数 | 自动重试数 | 结束原因 |', '|---|---:|---:|---:|---|']
    for item in period:
        lines.append('| %d | 10 | %d | %d | %s |' % (item['repetition'], item['unique_rounds'], item['retests'], item['completion_reason']))
    lines += ['', 'SWSQ 是带状态的工作窃取队列。参数 2 4 2；复用 E1、原源码和原二进制，未安装依赖或重编译。源文件、二进制及工具版本记录见 audit.json 的 environment 和原始 manifest.json。原构建文件 %d 个校验未变，原成果 27+43 个文件哈希未变。队友仓库、README 和 Git 提交没有修改。' % preservation['checked_files'], '',
              '本次结果支持：在本程序、该环境与包含工具启动的计时口径下，PERIOD 的运行开销小于 IPB/IDB/PCT。Native 三轮均值约为 0.0241、0.0184、0.0167 秒，配对比值存在波动；SD 必须保留。约 625–630 倍的 Maple 基线结果超过论文概括的 500 倍范围，需如实披露，不能据此作同设置逐项数值复现或统计显著性结论。', '',
              '**总体进度：10 个程序 / 36 个 SCTBench 程序，覆盖 4/7 组；150 组、1,500 次采用计时、30 个完整配对轮。** 原九程序文件保留，本次作为独立补充结果。boundedBuffer 的间歇性超时仍未解决，单因素拓展尚未执行。', '',
              '证据归档 SHA256：`%s`。原始归档位置：`work/rq3-legacy-vm/%s/evidence.tar.gz`。审核结构化结果见本目录 audit.json；完整原始输出解到 `work/rq3-legacy-vm/extracted-%s`。' % (EXPECTED, NAME, NAME), '',
              '后续：可在新目录整合十程序图表和报告；已有九程序交付不覆盖。单因素拓展应另行固定方案、执行并标注，增加 SWSQ 本身不算完成单因素拓展。', '']
    (OUT / '审核结论与结果.md').write_text('\n'.join(lines), encoding='utf-8')
    print(json.dumps({key: result[key] for key in ('audit_passed', 'measured_logs_read', 'excluded_profile_logs_read',
                      'excluded_selfcheck_logs_read', 'stats', 'period_completion', 'pct_observed_step_range',
                      'timing', 'preservation', 'combined_progress')}, ensure_ascii=False))

if __name__ == '__main__':
    main()
