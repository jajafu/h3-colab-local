"""Minimal termios shim so Google's colab CLI can be imported on Windows.

Only the interactive console (colab ssh / colab repl) needs raw-terminal mode.
Everything else (new / exec / run / ls / upload / download / stop) works fine
without it, so the calls below are safe no-ops.
"""
import signal

TCSANOW = 0
TCSADRAIN = 1
TCSAFLUSH = 2
TCIOFLUSH = 3

# Windows has no SIGWINCH; console.py only registers it for terminal resize.
if not hasattr(signal, 'SIGWINCH'):
    signal.SIGWINCH = getattr(signal, 'SIGBREAK', 21)


def tcgetattr(fd):
    return []


def tcsetattr(fd, when, attributes):
    return None


def tcdrain(fd):
    return None
