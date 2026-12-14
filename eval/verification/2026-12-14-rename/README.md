# 2026-12-14 项目改名验证证据

本目录是「海淘选购」改名的原始证据，不修改历史评测目录中的旧记录。

| 文件 | 内容 | 结果 |
| --- | --- | --- |
| `frontend-test.log` | 前端 Vitest 全量 | 19 files / 248 tests passed |
| `frontend-build.log` | `tsc -b && vite build` | 通过 |
| `backend-smoke.log` | `compileall` + 提示词/配置/服务装配导入 | 通过 |
| `backend-pytest-summary.log` | 后端全量测试摘要 | 6 failed / 2149 passed / 45 skipped |
| `backend-pytest-windows-failures.log` | 6 条失败的原始 traceback | 5 条 Windows 权限/符号链接，1 条 canonical_duplicate_rate 待查 |
| `data-migration.log` | 本地数据库改名与内部键迁移 | 8 条迁移，残留 0 |
| `data-integrity.log` | `pragma integrity_check` | ok；8 条会话状态 |
| `residual-scan.log` | 旧品牌/旧前缀残留 | 源码与文件名 0 命中；历史评测证据保留 |
| `harness-impact.log` | Harness 影响面 | 需要 contracts + smoke |
| `harness-contracts/` | 确定性契约 | 未通过：5 条 Windows 权限/符号链接失败，exit 2 |
| `harness-smoke/` | 一次被取消的 smoke | 契约未过，未进入模型调用；保留 `ABORTED.md` |
| `harness-smoke-diagnostic/` | `--skip-contracts` 真实模型诊断 | 未通过：12/12 `PermissionDeniedError` |

说明：

- 本机没有 `uv`，所有 Harness 命令使用等价的 `python -m scripts.eval.harness ...`。
- 真实模型调用使用 `.env` 中的网关配置，未在证据中写入密钥。
- `--skip-contracts` 运行只是诊断，不能作为提交门禁或发布依据。
