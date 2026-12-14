# 已取消的 Smoke 运行

该目录来自一次未完成的 `--profile smoke` 运行，保留原始文件以便追溯，不作为通过证据。

- 取消时间：2026-12-14 18:13（Asia/Shanghai）。
- 原因：runner 先执行确定性契约测试；本机 Windows 上 5 条 `test_harness_evaluation.py` 用例因 POSIX 0600 权限断言和符号链接特权限制失败，runner 在契约不通过时不会进入真实模型调用。
- 已保留：`contracts.xml`、`contracts.log`、`manifest.json`、`report.html`。
- 真实模型诊断另见 `../harness-smoke-diagnostic/`；该诊断使用 `--skip-contracts`，结论为模型访问被拒，同样未通过。
