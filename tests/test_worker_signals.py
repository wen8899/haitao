# -*- coding: utf-8 -*-
"""worker 退出信号注册：Windows ProactorEventLoop 的回退路径。"""
import signal

from app.worker import install_stop_handlers


class _UnsupportedLoop:
    """模拟不支持 add_signal_handler 的 Windows 事件循环。"""

    def __init__(self) -> None:
        self.attempted: list[int] = []
        self.scheduled: list = []

    def add_signal_handler(self, sig, handler) -> None:
        self.attempted.append(sig)
        raise NotImplementedError

    def call_soon_threadsafe(self, callback) -> None:
        self.scheduled.append(callback)


def test_install_stop_handlers_falls_back_to_signal_signal(monkeypatch):
    loop = _UnsupportedLoop()
    registered: dict[int, object] = {}
    monkeypatch.setattr(signal, "signal", lambda sig, handler: registered.__setitem__(sig, handler))

    stopped = []
    install_stop_handlers(loop, lambda *_: stopped.append(True))

    assert loop.attempted == [signal.SIGTERM, signal.SIGINT]
    assert set(registered) == {signal.SIGTERM, signal.SIGINT}

    # 信号处理器不能直接操作事件循环，必须先调回事件循环线程。
    registered[signal.SIGINT](None, None)
    assert stopped == []
    assert len(loop.scheduled) == 1
    loop.scheduled[0]()
    assert stopped == [True]


class _SupportedLoop:
    def __init__(self) -> None:
        self.handlers: dict[int, object] = {}

    def add_signal_handler(self, sig, handler) -> None:
        self.handlers[sig] = handler

    def call_soon_threadsafe(self, callback) -> None:  # pragma: no cover - 不应走到
        raise AssertionError("支持 add_signal_handler 时不应回退")


def test_install_stop_handlers_prefers_event_loop_handler(monkeypatch):
    loop = _SupportedLoop()

    def fail_signal(*_args, **_kwargs):
        raise AssertionError("支持 add_signal_handler 时不应调用 signal.signal")

    monkeypatch.setattr(signal, "signal", fail_signal)
    stop = lambda *_: None

    install_stop_handlers(loop, stop)

    assert loop.handlers == {signal.SIGTERM: stop, signal.SIGINT: stop}
