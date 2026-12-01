"""Minimal tty shim for Windows (see termios.py in this folder)."""


def setraw(fd, when=0):
    return None


def setcbreak(fd, when=0):
    return None
