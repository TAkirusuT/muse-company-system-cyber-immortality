# cyber-immortality scripts（细节下沉，SKILL.md 只留指针）

纯 Python 标准库，无依赖。退出码：0 正常 / 1 警告 / 2 硬超限或密钥命中 / 3 冲突。

## inspect_pack.py — 打包前巡检

```bash
python3 scripts/inspect_pack.py <同步包目录>
```

包 >5MB 警告、>10MB 硬停先瘦身；handover-brief.md >8KB 警告。

## pack_diff_redact.py — 增量比对 + 脱敏

```bash
python3 scripts/pack_diff_redact.py <包目录> --prev-version <上一版VERSION.md> \
  [--write-manifest <新清单文件>] [--redact-to <脱敏副本目录>]
```

- 比对上一版 VERSION.md 清单输出 added/removed/changed；旧清单无 size/hash 时 changed 标 unknown-no-hash 并全量扫描。用 `--write-manifest` 生成带 `path | size | sha256:` 的新清单贴回 VERSION.md，下一版即可精确增量。
- 正则扫常见密钥格式（sk-、ghp_ 等 GitHub token、AKIA、Bearer、私钥块、api_key/secret/password 赋值），只报文件:行号+类型，永不打印密钥值。默认只告警不动源文件；`--redact-to` 生成替换为 `[REDACTED-IN-SYNC-PACK]` 的副本，打包用副本。
- 扫描是兜底不是保证：命中必处理，未命中仍按红线人工过目变更文件。

## conflict_check.py — 并发冲突保护（pull/apply 前必跑）

```bash
python3 scripts/conflict_check.py --local ~/memory/departments \
  --incoming <包内memory/departments> [--baseline <上次应用的VERSION.md>] [--apply]
```

判定（sha256 为准，mtime 只作参考）：相同跳过；有 baseline 且只有 incoming 变 → 安全应用；只有本地变 → 保本地；两边都变、或无 baseline 且不同 → 冲突：本地不动，incoming 存为 `<名>.conflict-<时间戳>.md`，必须提示用户裁决（选一边或手动合并后删冲突副本）。本地独有文件不删（删除须用户确认）。默认 dry-run，确认清单后加 `--apply`。
