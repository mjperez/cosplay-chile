"""Ajustes del escaneo activo autenticado de ZAP para el prototipo Cosplay Chile."""

def zap_started(zap, target):
    zap.ascan.set_option_max_scan_duration_in_mins(8)
    zap.ascan.set_option_max_rule_duration_in_mins(2)
    zap.ascan.set_option_thread_per_host(4)
    return zap, target
