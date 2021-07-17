import logging
import error_output
import warning_output

def write_critical():
    logging.critical('记录文件main.py的日志')

warning_output.write_warning()
write_critical()
error_output.error_output()
