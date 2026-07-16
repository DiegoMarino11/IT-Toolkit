import os
import platform
import socket

import psutil


def get_cpu():
    return psutil.cpu_percent(interval=0.5)


def get_ram():
    return psutil.virtual_memory().percent


def get_disk():
    return psutil.disk_usage("C:\\").percent


def get_hostname():
    return socket.gethostname()


def get_user():
    return os.getlogin()


def get_os():
    return platform.system() + " " + platform.release()


def get_processor():
    return platform.processor()


def get_architecture():
    return platform.machine()