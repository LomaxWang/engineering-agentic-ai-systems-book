# Chapter 27 · Open-loop load and pool contention

From the repository root, run `uv sync --locked --extra test` and activate the environment. The local quote service uses timed waits. The commands below change only the global connection limit. Each output directory must be new.

```sh
python examples/ch27/benchmark.py --level peak --connections 8 --output outputs/ch27/pool-8
python examples/ch27/benchmark.py --level peak --connections 1 --output outputs/ch27/pool-1
```

The [load profile](load_profile.yaml) supplies the task mix, seed, per-task parallelism, queue capacity and planned arrivals. Eight task workers draw from a bounded FIFO queue. The connection pool limits concurrent quote calls across all workers. A full queue rejects an arrival immediately. Successful tasks return every requested quote index. The runner does not contact a provider or measure procurement accuracy.

**Keep the clocks separate.** The analytical estimate uses the original profile. Each task consumes 1.8 calls on average at 0.75 connection seconds per call. Eight connections give an ideal ceiling of about 356 tasks/minute. This estimate assumes the pool is the only limit. The illustrative 160/180 thresholds in the chapter are hypotheses.

The default `--scale 0.01` compresses the arrival schedule, sleep times and windows by 100. A peak plan of 120 tasks per profile minute then schedules 600 arrivals in three wall seconds. All recorded durations are wall seconds and measured rates are per wall minute. Timer resolution and scheduling overhead remain unscaled. Use `--scale 1` for the original timing (eight minutes per level plus any remaining drain). Neither setting measures production capacity.

- Compare `send_lag_s`, `pool_wait_s`, queue counts and rejections before interpreting throughput. Each JSONL file includes planned and actual timestamps plus per-call waits.
- In `report.json`, the arrival cohort includes every receipt in the half-open window, even if rejected or completed later. Successful throughput counts successful **end** events inside that window, including warm-up arrivals. Latencies use nearest ranks with sample counts. Empty cohorts have null percentiles.
- Use `--level staircase` for seven separately reset levels, `mixed_capacity_check` for three comparison levels, or `burst` for a spike followed by recovery. Options for `--variant` are `serial`, `bounded_small_queue` and `bounded_large_queue`. The full procurement protocol also requires separate cold-start, cost, quality and provider measurements.

## 中文说明

固定任务组合与异步工作协程数，先比较 8 个与 1 个连接下的等待、拒绝和成功吞吐。默认将计划间隔、服务等待和窗口压缩到原来的百分之一，输出使用本机实测秒和每分钟速率。使用 `--scale 1` 恢复原时间尺度。成功吞吐按完成时刻统计，延迟样本按接收时刻入组并跟踪到终态。冷却期后仍未完成的任务另记数量。程序不会访问真实报价系统。
